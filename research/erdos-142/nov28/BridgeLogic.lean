import Init

namespace EightDigitsBridge
set_option maxRecDepth 200000
set_option maxHeartbeats 10000000

def Free (xs : List Nat) : Prop :=
  ∀ a ∈ xs, ∀ b ∈ xs, ∀ c ∈ xs, a+c=2*b → a=b

def SortedFrom (lower : Nat) : List Nat → Bool
  | [] => true
  | a::tail => decide (lower≤a) && SortedFrom (a+1) tail

theorem sorted_correct {xs : List Nat} {lower : Nat} (ok : SortedFrom lower xs = true) :
    xs.Nodup ∧ ∀ a ∈ xs, lower ≤ a := by
  induction xs generalizing lower with
  | nil => simp
  | cons head tail ih =>
    simp only [SortedFrom, Bool.and_eq_true, decide_eq_true_eq] at ok
    obtain ⟨unique, after⟩ := ih ok.2
    refine ⟨List.nodup_cons.mpr ⟨?_,unique⟩, ?_⟩
    · intro present
      have := after head present
      omega
    · intro a ha
      rcases List.mem_cons.mp ha with eq | h
      · omega
      · have := after a h
        omega

/-- Both masks may be supplied explicitly. Only their tested membership is needed. -/
def Hits (xs : List Nat) (bound direct reflected : Nat) : Prop :=
  ∀ a ∈ xs, a ≤ bound ∧ direct.testBit a = true ∧ reflected.testBit (bound-a) = true

instance (xs : List Nat) (bound u v : Nat) : Decidable (Hits xs bound u v) := by
  unfold Hits
  infer_instance

theorem mask_free {xs : List Nat} {B u v : Nat} (members : Hits xs B u v)
    (checked : ∀ b ∈ xs, (u <<< B) &&& (v <<< (2*b)) = 1 <<< (B+b)) :
    Free xs := by
  intro a ha b hb c hc eq
  obtain ⟨_, hA, _⟩ := members a ha
  obtain ⟨cBound, _, hC⟩ := members c hc
  have aligned : B+a = 2*b+(B-c) := by omega
  have left : (u <<< B).testBit (B+a) = true := by
    simp [Nat.testBit_shiftLeft, hA]
  have right : (v <<< (2*b)).testBit (B+a) = true := by
    rw [aligned]
    simp [Nat.testBit_shiftLeft, hC]
  have both : ((u <<< B) &&& (v <<< (2*b))).testBit (B+a) = true := by
    simp [Nat.testBit_and, left, right]
  rw [checked b hb, Nat.one_shiftLeft, Nat.testBit_two_pow, decide_eq_true_eq] at both
  omega

theorem mask_cross {xs ys : List Nat} {B u v : Nat} (members : Hits xs B u v)
    (checked : ∀ t ∈ ys, (u <<< (B+1)) &&& (v <<< (2*t)) = 0) :
    ∀ a ∈ xs, ∀ c ∈ xs, ∀ t ∈ ys, a+c+1 ≠ 2*t := by
  intro a ha c hc t ht eq
  obtain ⟨_, hA, _⟩ := members a ha
  obtain ⟨cBound, _, hC⟩ := members c hc
  have aligned : (B+1)+a = 2*t+(B-c) := by omega
  have left : (u <<< (B+1)).testBit ((B+1)+a) = true := by
    simp [Nat.testBit_shiftLeft, hA]
  have right : (v <<< (2*t)).testBit ((B+1)+a) = true := by
    rw [aligned]
    simp [Nat.testBit_shiftLeft, hC]
  have both : ((u <<< (B+1)) &&& (v <<< (2*t))).testBit ((B+1)+a) = true := by
    simp [Nat.testBit_and, left, right]
  rw [checked t ht, Nat.zero_testBit] at both
  contradiction

def fiber (H T : List Nat) (d : Nat) := if d = 0 then T else H
def sites (D H T : List Nat) :=
  D.flatMap (fun d => (fiber H T d).map (fun h => 3889*h+d+1))

theorem lift_mem {D H T : List Nat} {x : Nat} (hx : x ∈ sites D H T) :
    ∃ d ∈ D, ∃ h ∈ fiber H T d, 3889*h+d+1=x := by
  obtain ⟨d,hd,hx⟩ := List.mem_flatMap.mp hx
  exact ⟨d,hd,List.mem_map.mp hx⟩

theorem lift_nodup {D H T : List Nat} (dd : D.Nodup) (hh : H.Nodup) (tt : T.Nodup)
    (small : ∀ d ∈ D, d < 3889) : (sites D H T).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro d _
    have un : (fiber H T d).Nodup := by by_cases hd : d=0 <;> simp [fiber,hd,hh,tt]
    apply List.pairwise_map.mpr
    exact un.imp (by intro a b h eq; apply h; omega)
  · apply List.Pairwise.imp_of_mem _ dd
    intro a b ha hb different x hx y hy eq
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hy
    have sa := small a ha
    have sb := small b hb
    apply different
    omega

def DigitRows (D : List Nat) (mask : Nat) : Prop :=
  ∀ a ∈ D, ∀ b ∈ D,
    let c := (2*b+3889-a)%3889
    mask.testBit c = true → (a=b ∧ b=c) ∨ (b=0 ∧ a+c=3889)
instance (D : List Nat) (mask : Nat) : Decidable (DigitRows D mask) := by
  unfold DigitRows
  infer_instance

theorem lift_free {D H T : List Nat} {mask : Nat}
    (digit : ∀ x ∈ D, x<3889 ∧ mask.testBit x = true)
    (rows : DigitRows D mask) (hf : Free H) (tf : Free T)
    (cross : ∀ a ∈ H, ∀ c ∈ H, ∀ t ∈ T, a+c+1 ≠ 2*t) : Free (sites D H T) := by
  intro x hx y hy z hz eq
  obtain ⟨a,ha,i,hi,rfl⟩ := lift_mem hx
  obtain ⟨b,hb,j,hj,rfl⟩ := lift_mem hy
  obtain ⟨c,hc,k,hk,rfl⟩ := lift_mem hz
  have ha' := (digit a ha).1
  have hb' := (digit b hb).1
  have hc' := (digit c hc).1
  have modEq : (2*b+3889-a)%3889 = c := by omega
  have possibilities := rows a ha b hb
  simp only [modEq] at possibilities
  rcases possibilities (digit c hc).2 with ⟨ab,bc⟩ | ⟨zero,total⟩
  · clear modEq
    subst b
    subst c
    have hiEq : i+k=2*j := by omega
    have ij : i=j := by
      by_cases h : a=0
      · apply tf _ (by simpa [fiber,h] using hi) _ (by simpa [fiber,h] using hj)
                   _ (by simpa [fiber,h] using hk) hiEq
      · apply hf _ (by simpa [fiber,h] using hi) _ (by simpa [fiber,h] using hj)
                   _ (by simpa [fiber,h] using hk) hiEq
    omega
  · have apos : a≠0 := by omega
    have cpos : c≠0 := by omega
    apply False.elim
    apply cross i (by simpa [fiber,apos] using hi) k (by simpa [fiber,cpos] using hk)
                j (by simpa [fiber,zero] using hj)
    omega

theorem regular_length (D H T : List Nat) (pos : ∀ d ∈ D, d≠0) :
    (sites D H T).length = D.length * H.length := by
  induction D with
  | nil => simp [sites]
  | cons d ds ih =>
    have hd := pos d (by simp)
    have rest : ∀ b ∈ ds, b≠0 := fun b h => pos b (by simp [h])
    change ((fiber H T d).map _ ++ sites ds H T).length = (d::ds).length * H.length
    rw [List.length_append, List.length_map, ih rest]
    simp [fiber,hd,Nat.add_mul,Nat.add_comm]

end EightDigitsBridge
