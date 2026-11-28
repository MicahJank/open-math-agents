import Bridge292Data

namespace Uniform292Bridge
set_option maxRecDepth 200000
set_option maxHeartbeats 0
set_option exponentiation.threshold 10000

private theorem all_checks {xs : List Nat} {f : Nat → Prop} [DecidablePred f]
    (passed : xs.all (fun x => decide (f x)) = true) : ∀ x ∈ xs, f x :=
  fun x hx => of_decide_eq_true (List.all_eq_true.mp passed x hx)

private theorem high_members : Hits high 103073 highU highV :=
  all_checks (by decide)
private theorem center_members : Hits center 103073 centerU centerV :=
  all_checks (by decide)

private theorem high_free : Free high :=
  mask_free high_members (all_checks (by decide))
private theorem center_free : Free center :=
  mask_free center_members (all_checks (by decide))
private theorem no_carry : ∀ a ∈ high, ∀ c ∈ high, ∀ t ∈ center, a+c+1 ≠ 2*t :=
  mask_cross high_members (all_checks (by decide))

private theorem digit_members : ∀ d ∈ 0::digits, d<3889 ∧ digitMask.testBit d = true :=
  all_checks (by decide)

private theorem digit_rows : DigitRows (0::digits) digitMask := by
  have passed : (0::digits).all (fun a => (0::digits).all (fun b =>
    let c := (2*b+3889-a)%3889
    decide (digitMask.testBit c=true → (a=b ∧ b=c) ∨ (b=0 ∧ a+c=3889)))) = true := by decide
  intro a ha b hb
  exact of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp passed a ha) b hb)

def witness := sites (0::digits) high center

theorem witness_free : Free witness :=
  lift_free digit_members digit_rows high_free center_free no_carry

theorem witness_nodup : witness.Nodup :=
  lift_nodup (sorted_correct (lower:=0) (xs:=0::digits) (by decide)).1
    (sorted_correct (lower:=0) (xs:=high) (by decide)).1
    (sorted_correct (lower:=0) (xs:=center) (by decide)).1
    (fun d hd => (digit_members d hd).1)

theorem witness_length : witness.length=556159 := by
  have nz : ∀ d ∈ digits, d≠0 := all_checks (by decide)
  change ((fiber high center 0).map _ ++ sites digits high center).length=556159
  rw [List.length_append, List.length_map, regular_length _ _ _ nz]
  change center.length + digits.length * high.length = 556159
  decide

/-- The integer coordinates already start at 1 after translating both row lists by 11. -/
theorem witness_bounds : ∀ x ∈ witness, 1≤x ∧ x≤400850898 := by
  have dh : ∀ h ∈ high, h≤103026 := all_checks (by decide)
  have dt : ∀ t ∈ center, t≤103073 := all_checks (by decide)
  intro x hx
  obtain ⟨d,hd,h,hh,rfl⟩ := lift_mem hx
  have ds := (digit_members d hd).1
  by_cases zero : d=0
  · have hs := dt h (by simpa [fiber,zero] using hh)
    omega
  · have hs := dh h (by simpa [fiber,zero] using hh)
    omega

def HasSize (n : Nat) : Prop :=
  ∃ xs : List Nat, xs.Nodup ∧ xs.length=n ∧
    (∀ x ∈ xs, 1≤x ∧ x^195≤n^292) ∧ Free xs

theorem gap_all_sizes (n : Nat) (lo : 556128≤n) (hi : n≤556159) : HasSize n := by
  have room : 400850898^195 ≤ 556128^292 := by decide
  refine ⟨witness.take n, witness_nodup.take, ?_, ?_, ?_⟩
  · rw [List.length_take, witness_length, Nat.min_eq_left (by omega)]
  · intro x hx
    obtain ⟨pos,bd⟩ := witness_bounds x (List.mem_of_mem_take hx)
    exact ⟨pos,Nat.le_trans (Nat.pow_le_pow_left bd 195) (Nat.le_trans room (Nat.pow_le_pow_left lo 292))⟩
  · intro a ha b hb c hc
    exact witness_free a (List.mem_of_mem_take ha) b (List.mem_of_mem_take hb)
      c (List.mem_of_mem_take hc)

/-- Adjoins the finite proof to any all-positive complement in the same list formulation. -/
theorem unpuncture (outside : ∀ n : Nat, 1≤n → (n<556128 ∨ 556159<n) → HasSize n)
    (n : Nat) (pos : 1≤n) : HasSize n := by
  by_cases h : n<556128 ∨ 556159<n
  · exact outside n pos h
  · exact gap_all_sizes n (by omega) (by omega)

end Uniform292Bridge
#print axioms Uniform292Bridge.witness_free
#print axioms Uniform292Bridge.witness_nodup
#print axioms Uniform292Bridge.witness_length
#print axioms Uniform292Bridge.witness_bounds
#print axioms Uniform292Bridge.gap_all_sizes
#print axioms Uniform292Bridge.unpuncture
