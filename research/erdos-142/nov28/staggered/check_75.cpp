// Reproduce the three-grid exclusion from the 15-site candidates of check_grids.cpp.
// Compile with: c++ -O3 -std=c++20 -Wall -Wextra -pedantic check_75.cpp -o check_75
#include <algorithm>
#include <array>
#include <bit>
#include <compare>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
struct Pattern {
    Mask a, b;
    auto operator<=>(const Pattern&) const = default;
};

using LineCodes = std::array<std::uint8_t, 30>;
using HorizontalLine = std::array<int, 5>;
using Map = std::array<int, 25>;
constexpr unsigned rowTypes = 243;
constexpr int ternaryPlace[] = {1, 3, 9, 27, 81};
constexpr Mask fullPlane = (1u << 25) - 1;

void require(bool valid, const std::string& message) {
    if (!valid) throw std::runtime_error(message);
}

int site(int x, int y) { return x % 5 + 5 * (y % 5); }

Mask image(Mask mask, const Map& map) {
    Mask result = 0;
    for (; mask; mask &= mask - 1) result |= 1u << map[std::countr_zero(mask)];
    return result;
}

std::vector<Map> linearGroup() {
    std::vector<Map> maps;
    for (int a=0; a<5; ++a) for (int b=0; b<5; ++b)
    for (int c=0; c<5; ++c) for (int d=0; d<5; ++d) {
        if ((a*d - b*c) % 5 == 0) continue;
        Map map{};
        for (int p=0; p<25; ++p)
            map[p] = site(a*(p%5) + b*(p/5), c*(p%5) + d*(p/5));
        maps.push_back(map);
    }
    require(maps.size() == 480, "linear group size");
    return maps;
}

std::vector<Pattern> allPatterns(const char* path, const std::vector<Map>& group) {
    std::ifstream input(path);
    require(bool(input), "cannot open survivors15.txt");
    std::vector<Pattern> seed;
    Pattern p{};
    while (input >> p.a >> p.b) {
        require((p.a & p.b) == 0 && (p.a | p.b) <= fullPlane
                && std::popcount(p.a | p.b) == 15, "invalid 15-site candidate");
        seed.push_back(p);
    }
    require(input.eof() && (seed.size() == 33 || seed.size() == 111),
            "expected the 33 eightieth-grid or 111 sixteenth-grid candidates");
    std::vector<Pattern> out;
    out.reserve(seed.size() * 24000);
    for (const auto& linear : group) for (int t=0; t<25; ++t) {
        Map affine{};
        for (int i=0; i<25; ++i)
            affine[i] = site(linear[i]%5+t%5, linear[i]/5+t/5);
        for (const auto& s : seed) {
            const Mask a = image(s.a,affine), b = image(s.b,affine);
            out.push_back({a,b});
            out.push_back({b,a});
        }
    }
    std::sort(out.begin(),out.end());
    out.erase(std::unique(out.begin(),out.end()),out.end());
    require(out.size() == (seed.size()==33 ? 546000u : 1794000u), "full single-grid candidate count");
    return out;
}

std::vector<Pattern> fixedEndpointRepresentatives(const std::vector<Pattern>& all,
                                                   const std::vector<Map>& group) {
    // The maximum is now at horizontal zero. Only linear maps may be applied.
    std::set<Pattern> seen;
    std::vector<Pattern> reps;
    for (const auto& p : all) if (!seen.contains(p)) {
        reps.push_back(p);
        for (const auto& map : group) seen.insert({image(p.a,map), image(p.b,map)});
    }
    require(seen.size() == all.size(), "linear orbit coverage");
    return reps;
}

struct Plane {
    std::array<HorizontalLine, 30> lines{};
    Map negate{};
    Plane() {
        for (int p=0; p<25; ++p) negate[p] = site(5-p%5, 5-p/5);
        for (int d=0; d<6; ++d) for (int b=0; b<5; ++b)
            for (int i=0; i<5; ++i) lines[5*d+b][i] = d==5 ? site(b,i) : site(i,d*i+b);
    }
    LineCodes codes(Pattern p) const {
        LineCodes out{};
        for (int l=0; l<30; ++l) for (int k=0; k<5; ++k) {
            const int q = lines[l][k];
            out[l] += ternaryPlace[k] * (((p.a >> q) & 1u) + 2*((p.b >> q) & 1u));
        }
        return out;
    }
};

// Coordinates are encoded as (grid label in F3, height in F5, horizontal site).
// Side 5 represents a horizontal line, side 25 represents the horizontal plane.
template<int Side>
class Peeling {
    static constexpr int size = 3*5*Side;
    std::array<std::array<int,size>,size> mid{};
public:
    Peeling() {
        for (int p=0; p<size; ++p) for (int q=0; q<size; ++q) {
            const int grid = 2*(p/(5*Side) + q/(5*Side)) % 3;
            const int time = 3*((p/Side)%5 + (q/Side)%5) % 5;
            const int x = p%Side, y = q%Side;
            const int h = site(3*(x%5+y%5),3*(x/5+y/5));
            mid[p][q] = (5*grid + time)*Side + h;
        }
    }

    bool hasCore(const std::array<Pattern,3>& patterns) const {
        std::vector<int> active;
        for (int j=0; j<3; ++j) for (int t=0; t<4; ++t) {
            Mask mask = t<2 ? patterns[j].a : patterns[j].b;
            for (; mask; mask &= mask-1)
                active.push_back((5*j+t)*Side + std::countr_zero(mask));
        }
        while (!active.empty()) {
            std::array<bool,size> supported{};
            for (unsigned j=1; j<active.size(); ++j) for (unsigned i=0; i<j; ++i)
                supported[mid[active[i]][active[j]]] = true;
            auto end = std::remove_if(active.begin(),active.end(),
                [&](int p) { return !supported[p]; });
            if (end == active.end()) return true;
            active.erase(end,active.end());
        }
        return false;
    }
};

class LineTable {
    std::vector<std::uint8_t> entries;
    static std::size_t offset(int a, int b) { return (rowTypes*a + b)*rowTypes; }
public:
    LineTable() : entries(rowTypes*rowTypes*rowTypes, 2) {
        std::array<Pattern,rowTypes> decoded{};
        std::vector<std::array<int,rowTypes>> maps;
        for (int scale=1; scale<5; ++scale) for (int shift=0; shift<5; ++shift)
        for (bool swap : {false,true}) {
            std::array<int,rowTypes> map{};
            for (unsigned n=0; n<rowTypes; ++n) {
                unsigned digits = n;
                for (int i=0; i<5; ++i, digits/=3) {
                    int c = digits%3;
                    if (c==1) decoded[n].a |= 1u << i;
                    if (c==2) decoded[n].b |= 1u << i;
                    if (swap && c) c=3-c;
                    map[n] += ternaryPlace[(scale*i+shift)%5]*c;
                }
            }
            maps.push_back(map);
        }
        Peeling<5> test;
        for (unsigned a=0; a<rowTypes; ++a) for (unsigned b=a; b<rowTypes; ++b)
        for (unsigned c=b; c<rowTypes; ++c) {
            if (entries[offset(a,b)+c] != 2) continue;
            const bool allowed = !test.hasCore({decoded[a],decoded[b],decoded[c]});
            for (const auto& map : maps) {
                std::array<int,3> v{map[a],map[b],map[c]};
                std::sort(v.begin(),v.end());
                do { entries[offset(v[0],v[1])+v[2]] = allowed; }
                while (std::next_permutation(v.begin(),v.end()));
            }
        }
        require(std::find(entries.begin(),entries.end(),2)==entries.end(), "incomplete line table");
    }
    const std::uint8_t* completions(int first, int second) const {
        return entries.data()+offset(first,second);
    }
    void write(const std::string& path) const {
        std::ofstream stream(path,std::ios::binary);
        stream.write(reinterpret_cast<const char*>(entries.data()),entries.size());
        stream.close();
        require(bool(stream),"line table write failed");
    }
};

struct Candidate {
    Pattern p;
    LineCodes lines;
};

struct RootCandidates {
    using Buckets = std::array<std::vector<unsigned>,rowTypes>;
    std::vector<Pattern> masks;
    std::vector<LineCodes> lines;
    std::array<Buckets,30> byLine;
    std::array<std::vector<int>,2> scores;
    void add(const Candidate& c) {
        const auto next = static_cast<unsigned>(masks.size());
        for (int l=0; l<30; ++l) byLine[l][c.lines[l]].push_back(next);
        masks.push_back(c.p);
        lines.push_back(c.lines);
    }
    void rankLines(const LineTable& table) {
        // All lines through zero are equivalent under GL(2,5), as are the other lines.
        // Scores only order the work. The test below always visits the actual buckets.
        for (int type=0; type<2; ++type) {
            scores[type].assign(rowTypes*rowTypes,0);
            for (unsigned a=0; a<rowTypes; ++a) for (unsigned b=0; b<rowTypes; ++b) {
                const auto allow = table.completions(a,b);
                for (unsigned c=0; c<rowTypes; ++c)
                    if (allow[c]) scores[type][a*rowTypes+b] += static_cast<int>(byLine[type][c].size());
            }
        }
    }
};

bool exposedAtZero(Pattern p, Pattern negated, int t) {
    if (!(p.a & 1u)) return false; // t=0 and t=1 are in band A
    for (int time=0; time<4; ++time) {
        const int partner = (2*t - time + 5) % 5;
        if (partner == 4) continue;
        const Mask first = time<2 ? p.a : p.b;
        const Mask other = partner<2 ? negated.a : negated.b;
        Mask both = first & other;
        if (time == partner) both &= ~1u; // discard the endpoint repeated at the origin
        if (both) return false;
    }
    return true;
}

struct Counts {
    std::uint64_t endpointPairs=0, rootChoices=0, lineSurvivors=0, survivors=0;
};

void checkEndpoint(const Candidate& fixed, int t, const std::vector<Candidate>& all,
                   const RootCandidates& roots, const Map& negate, const LineTable& table,
                   const Peeling<25>& test, Counts& counts, std::ostream* finalists) {
    const Mask negA = image(fixed.p.a,negate), negB = image(fixed.p.b,negate);
    // At t=0 an A,A or B,B pair across the two other grids supplies the midpoint.
    // At t=1 the possible types are A,A and the two orders of A,B.
    const Mask forbidA = t==0 ? negA : negA|negB;
    const Mask forbidB = t==0 ? negB : negA;
    for (const auto& other : all) {
        if ((other.p.a & forbidA) || (other.p.b & forbidB)) continue;
        ++counts.endpointPairs;
        counts.rootChoices += roots.masks.size();

        // Three equal colours above one horizontal site give a three-point core.
        const Mask sameA = fixed.p.a & other.p.a, sameB = fixed.p.b & other.p.b;
        if (sameA & 1u) continue;
        std::array<const std::uint8_t*,30> allowed{};
        std::array<int,30> order{}, scores{};
        for (int l=0; l<30; ++l) {
            order[l]=l;
            const int a=fixed.lines[l], b=other.lines[l];
            allowed[l]=table.completions(a,b);
            scores[l]=roots.scores[l%5!=0][a*rowTypes+b];
        }
        std::partial_sort(order.begin(),order.begin()+3,order.end(),
            [&](int x,int y){ return scores[x]<scores[y]; });
        const int first=order[0];
        for (unsigned code=0; code<rowTypes; ++code) if (allowed[first][code]) {
            for (unsigned i : roots.byLine[first][code]) {
                const auto& line=roots.lines[i];
                if (!allowed[order[1]][line[order[1]]] || !allowed[order[2]][line[order[2]]]) continue;
                Pattern middle=roots.masks[i];
                if ((sameA & middle.a) || (sameB & middle.b)) continue;
                bool pass=true;
                for (int l=0; l<30; ++l) if (!allowed[l][line[l]]) { pass=false; break; }
                if (!pass) continue;
                ++counts.lineSurvivors;
                if (finalists) *finalists << fixed.p.a << ' ' << fixed.p.b << ' '
                    << other.p.a << ' ' << other.p.b << ' ' << middle.a << ' ' << middle.b << '\n';
                if (!test.hasCore({fixed.p,other.p,middle})) ++counts.survivors;
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc<2 || argc>3) {
        std::cerr << "Usage: check_75 single_grid_candidates.txt [finalists.txt]\n";
        return 2;
    }
    try {
        const auto group = linearGroup();
        const auto patterns = allPatterns(argv[1],group);
        const auto fixed = fixedEndpointRepresentatives(patterns,group);
        const Plane plane;
        const LineTable lineTable;
        if (argc==3) lineTable.write(std::string(argv[2]) + ".lines.bin");
        const Peeling<25> test;
        std::vector<Candidate> data;
        data.reserve(patterns.size());
        std::array<RootCandidates,2> roots;
        for (auto p : patterns) {
            data.push_back({p,plane.codes(p)});
            Pattern negated{image(p.a,plane.negate),image(p.b,plane.negate)};
            for (int t=0; t<2; ++t) if (exposedAtZero(p,negated,t)) roots[t].add(data.back());
        }
        for (auto& list : roots) list.rankLines(lineTable);
        const bool coarse = patterns.size()==1794000;
        require(fixed.size()==(coarse ? 3746u : 1146u)
                && roots[0].masks.size()==(coarse ? 79680u : 28320u)
                && roots[1].masks.size()==(coarse ? 6720u : 2400u), "marked orbit counts");
        std::cout << patterns.size() << " patterns, " << fixed.size() << " linear orbits.\n"
                  << roots[0].masks.size() << " and " << roots[1].masks.size()
                  << " patterns have an exposed zero at heights 0 and 1." << std::endl;
        std::ofstream output;
        if (argc==3) {
            output.open(argv[2]);
            require(bool(output),"cannot open finalists output");
        }
        std::vector<Counts> perEndpoint(fixed.size());
        std::vector<std::string> records(argc==3 ? fixed.size() : 0);
        // Each worker writes its own orbit. Output order is independent of scheduling.
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic)
#endif
        for (int k=0; k<static_cast<int>(fixed.size()); ++k) {
            Candidate end{fixed[k],plane.codes(fixed[k])};
            std::ostringstream stream;
            for (int t=0; t<2; ++t)
                checkEndpoint(end,t,data,roots[t],plane.negate,lineTable,test,perEndpoint[k],argc==3?&stream:nullptr);
            if (argc==3) records[k]=stream.str();
        }
        Counts counts;
        for (std::size_t k=0; k<fixed.size(); ++k) {
            const auto& result=perEndpoint[k];
            counts.endpointPairs+=result.endpointPairs;
            counts.rootChoices+=result.rootChoices;
            counts.lineSurvivors+=result.lineSurvivors;
            counts.survivors+=result.survivors;
            if (argc==3) output<<records[k];
        }
        if (argc==3) { output.close(); require(bool(output),"finalists write failed"); }
        std::cout << counts.endpointPairs << " endpoint pairs with a possible maximum.\n"
                  << counts.rootChoices << " normalized choices before line tests.\n"
                  << counts.lineSurvivors << " choices pass all 30 line tests.\n"
                  << counts.survivors << " choices have empty full midpoint core.\n";
        require(counts.endpointPairs==(coarse ? 22061483ull : 1871125ull)
                && counts.rootChoices==(coarse ? 1752244912320ull : 52891634400ull)
                && counts.lineSurvivors==(coarse ? 1034836ull : 37553ull), "coverage counts");
        return counts.survivors==0 ? 0 : 1;
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 2;
    }
}
