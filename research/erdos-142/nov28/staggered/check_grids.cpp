// Enumerate two-band samples on the 25 horizontal fifth-torsion points.
// Build: c++ -std=c++20 -O3 check_grids.cpp -o check_grids
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
constexpr int planeSize = 25;
constexpr Mask universe = (Mask{1} << planeSize) - 1;
using PlaneLine = std::array<int, 5>;
using Action = std::array<std::array<Mask, 32>, 5>;

int point(int x, int y) { return x % 5 + 5 * (y % 5); }

std::vector<Action> affineGroup() {
    std::vector<Action> group;
    for (int a = 0; a < 5; ++a) for (int b = 0; b < 5; ++b)
    for (int c = 0; c < 5; ++c) for (int d = 0; d < 5; ++d) {
        if ((a * d - b * c) % 5 == 0) continue;
        for (int u = 0; u < 5; ++u) for (int v = 0; v < 5; ++v) {
            Action table{};
            for (int y = 0; y < 5; ++y) for (unsigned row = 1; row < 32; ++row) {
                const int x = std::countr_zero(row);
                const int image = point(a*x + b*y + u, c*x + d*y + v);
                table[y][row] = table[y][row & (row-1)] | (Mask{1} << image);
            }
            group.push_back(table);
        }
    }
    if (group.size() != 12000) throw std::logic_error("affine group size");
    return group;
}

Mask transform(Mask original, const Action& action) {
    Mask image = 0;
    for (int y = 0; y < 5; ++y) image |= action[y][(original >> (5*y)) & 31];
    return image;
}

std::vector<PlaneLine> affineLines() {
    std::vector<PlaneLine> result;
    for (int slope = 0; slope <= 5; ++slope) for (int offset = 0; offset < 5; ++offset) {
        PlaneLine line{};
        for (int t = 0; t < 5; ++t)
            line[t] = slope == 5 ? point(offset,t) : point(t,slope*t + offset);
        result.push_back(line);
    }
    return result;
}

struct HeightGrid {
    int period;
    std::array<std::vector<int>, 2> levels;
};

std::vector<int> inclusiveRange(int low, int high) {
    std::vector<int> values;
    for (int value = low; value <= high; ++value) values.push_back(value);
    return values;
}

// The five-level test is a translated coset: 7/40 + j/5 for j = 0,1,2,3.
// All its points and all the sixteenth levels also occur in the eightieth grid.
const HeightGrid fifths{5, {{{0,1}, {2,3}}}};
const HeightGrid sixteenths{16, {{inclusiveRange(2,6), inclusiveRange(9,13)}}};
const HeightGrid eightieths{80, {{inclusiveRange(9,31), inclusiveRange(44,66)}}};

class Midpoints {
    std::array<std::array<int, planeSize>, planeSize> horizontal{};
public:
    Midpoints() {
        for (int a = 0; a < planeSize; ++a) for (int b = 0; b < planeSize; ++b)
            horizontal[a][b] = point(3*(a%5 + b%5), 3*(a/5 + b/5));
    }

    bool hasCore(const std::vector<int>& sites, Mask colours, const HeightGrid& grid) const {
        const int ambient = planeSize * grid.period;
        std::vector<int> multiplicity(ambient), points;
        std::vector<char> present(ambient);
        for (unsigned j = 0; j < sites.size(); ++j) {
            for (int time : grid.levels[(colours >> j) & 1]) {
                const int index = sites[j] + planeSize * time;
                points.push_back(index);
                present[index] = true;
            }
        }

        // Enumerate the one or two roots of 2y = x+z at the selected modulus.
        auto visitMidpoints = [&](int x, int z, auto visit) {
            const int timeSum = x / planeSize + z / planeSize;
            const int base = horizontal[x % planeSize][z % planeSize];
            if (grid.period % 2 == 1) {
                const int t = ((grid.period + 1) / 2 * timeSum) % grid.period;
                const int y = base + planeSize * t;
                if (present[y]) visit(y);
            } else if (timeSum % 2 == 0) {
                const int t = (timeSum / 2) % (grid.period / 2);
                for (int y : {base + planeSize*t, base + planeSize*t + ambient/2})
                    if (present[y]) visit(y);
            }
        };

        for (unsigned i = 0; i < points.size(); ++i)
            for (unsigned j = 0; j < i; ++j)
                visitMidpoints(points[i], points[j], [&](int y) { ++multiplicity[y]; });

        std::vector<int> queue;
        for (int p : points) if (multiplicity[p] == 0) queue.push_back(p);
        for (unsigned j = 0; j < queue.size(); ++j) {
            const int erased = queue[j];
            present[erased] = false;
            for (int other : points) if (present[other]) {
                visitMidpoints(erased, other, [&](int y) {
                    if (--multiplicity[y] == 0) queue.push_back(y);
                });
            }
        }
        return queue.size() != points.size();
    }
};

std::array<bool,243> forbiddenLines(const Midpoints& midpoint) {
    std::array<bool,243> forbidden{};
    int full = 0;
    for (int ternary = 0; ternary < 243; ++ternary) {
        std::vector<int> sites;
        Mask colours = 0;
        int digits = ternary;
        for (int i = 0; i < 5; ++i, digits /= 3) {
            int colour = digits % 3;
            if (!colour) continue;
            if (colour == 2) colours |= Mask{1} << sites.size();
            sites.push_back(i);
        }
        forbidden[ternary] = midpoint.hasCore(sites,colours,fifths);
        if (sites.size() == 5 && forbidden[ternary]) ++full;
    }
    if (full != 32) throw std::logic_error("a full affine line passed the test");
    return forbidden;
}

struct ColourRestriction {
    Mask support = 0;
    std::vector<Mask> forbidden;
};

std::vector<ColourRestriction> lineRestrictions(
    const std::vector<PlaneLine>& lines, const std::array<bool,243>& lineTable,
    const std::array<int,planeSize>& rank) {
    std::vector<ColourRestriction> restrictions;
    for (const auto& line : lines) {
        ColourRestriction r;
        for (int p : line) if (rank[p] >= 0) r.support |= Mask{1} << rank[p];
        if (std::popcount(r.support) != 4) continue;
        for (Mask selected = r.support;; selected = (selected-1) & r.support) {
            int ternary = 0, digit = 1;
            for (int p : line) {
                if (rank[p] >= 0) ternary += digit * (1 + ((selected >> rank[p]) & 1));
                digit *= 3;
            }
            if (lineTable[ternary]) r.forbidden.push_back(selected);
            if (!selected) break;
        }
        restrictions.push_back(std::move(r));
    }
    return restrictions;
}

struct Enumeration {
    unsigned supports = 0, representatives = 0, lineFiltered = 0;
    unsigned permittedAfterSixteenths = 0;
    std::vector<std::pair<Mask,Mask>> survivors;
    std::vector<std::pair<Mask,Mask>> fifteenAfterSixteenths;
};

Enumeration enumerate(int target, const std::vector<Action>& group, const Midpoints& midpoint) {
    const auto lines = affineLines();
    const auto forbidden = forbiddenLines(midpoint);
    std::vector<Mask> lineSupports;
    for (const auto& line : lines) {
        Mask support = 0;
        for (int p : line) support |= Mask{1} << p;
        lineSupports.push_back(support);
    }
    std::vector<bool> seen(Mask{1} << planeSize);
    Enumeration out;
    Mask occupied = (Mask{1} << target) - 1;
    while (occupied <= universe) {
        const bool fullLine = std::any_of(lineSupports.begin(),lineSupports.end(),
            [&](Mask l) { return (occupied & l) == l; });
        if (!fullLine) ++out.supports;
        if (!fullLine && !seen[occupied]) {
            ++out.representatives;
            for (const Action& action : group) seen[transform(occupied,action)] = true;
            std::vector<int> sites;
            std::array<int,planeSize> rank;
            rank.fill(-1);
            for (int i = 0; i < planeSize; ++i) if ((occupied >> i) & 1) {
                rank[i] = static_cast<int>(sites.size());
                sites.push_back(i);
            }
            const auto restrictions = lineRestrictions(lines,forbidden,rank);
            // The reflection swapping the two height bands lets us fix the final colour.
            for (Mask colours = 0; colours < (Mask{1} << (target-1)); ++colours) {
                bool allowed = true;
                for (const auto& r : restrictions) {
                    const Mask part = colours & r.support;
                    if (std::find(r.forbidden.begin(),r.forbidden.end(),part) != r.forbidden.end()) {
                        allowed = false;
                        break;
                    }
                }
                if (!allowed) continue;
                ++out.lineFiltered;
                if (midpoint.hasCore(sites,colours,fifths) ||
                    midpoint.hasCore(sites,colours,sixteenths)) continue;
                ++out.permittedAfterSixteenths;
                Mask second = 0;
                for (unsigned i = 0; i < sites.size(); ++i)
                    if ((colours >> i) & 1) second |= Mask{1} << sites[i];
                if (target == 15) out.fifteenAfterSixteenths.emplace_back(occupied ^ second,second);
                if (midpoint.hasCore(sites,colours,eightieths)) continue;
                out.survivors.emplace_back(occupied ^ second,second);
            }
        }
        // Next bit mask with this population count, in increasing numerical order.
        const Mask lowest = occupied & -occupied, carry = occupied + lowest;
        occupied = carry | (((occupied ^ carry) >> 2) / lowest);
    }
    return out;
}

void saveSides(const std::filesystem::path& directory, int n,
               const Enumeration& results, const std::vector<Action>& group) {
    std::vector<unsigned char> table(Mask{1} << 22);
    std::ofstream list(directory / ("survivors" + std::to_string(n) + ".txt"));
    for (auto [first,second] : results.survivors) {
        list << first << ' ' << second << '\n';
        for (Mask side : {first,second}) for (const auto& action : group) {
            const Mask image = transform(side,action);
            table[image/8] |= 1u << (image % 8);
        }
    }
    std::ofstream bits(directory / ("side" + std::to_string(n) + ".bin"),std::ios::binary);
    bits.write(reinterpret_cast<const char*>(table.data()),table.size());
    if (!list || !bits) throw std::runtime_error("writing mask tables failed");
    unsigned count = 0;
    for (unsigned char byte : table) count += std::popcount(byte);
    std::cout << "Distinct possible " << n << "-point side masks: " << count << '\n';
}

int main(int argc,char** argv) {
    if (argc > 2) { std::cerr << "Usage: check_grids [output_directory]\n"; return 2; }
    if (argc == 2) std::filesystem::create_directories(argv[1]);
    const auto group = affineGroup();
    const Midpoints midpoint;
    for (int n : {16,15,14}) {
        auto result = enumerate(n,group,midpoint);
        std::cout << n << " columns: " << result.supports << " supports without full lines, "
                  << result.representatives << " support orbits, " << result.lineFiltered
                  << " line-filtered colourings, " << result.survivors.size()
                  << " surviving colourings of the orbit representatives.\n";
        if (argc == 2 && n != 16) saveSides(argv[1],n,result,group);
        if (n == 16 && result.permittedAfterSixteenths != 0) return 1;
        if (n == 15) {
            if (result.fifteenAfterSixteenths.size() != 111) return 1;
            if (argc == 2) {
                std::ofstream list(std::filesystem::path(argv[1]) / "survivors15_at_16.txt");
                for (auto [a,b] : result.fifteenAfterSixteenths) list << a << ' ' << b << '\n';
                if (!list) throw std::runtime_error("writing sixteenth-grid candidates failed");
            }
        }
        const unsigned expected = n==16 ? 0 : (n==15 ? 33 : 3185);
        if (result.survivors.size() != expected) return 1;
    }
}
