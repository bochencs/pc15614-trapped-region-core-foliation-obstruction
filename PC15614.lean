import Mathlib.Topology.Connected.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Lemmas for the three-region obstruction. The topology lemmas apply to arbitrary
topological spaces. The curvature lemmas check the pointwise scalar reductions
after the tensor and differentiation steps of the accompanying proof.
-/
namespace ThreeRegions
open Set

variable {X : Type*} [TopologicalSpace X] {C U S : Set X}

/-- Any connected test surface meeting the excised set still meets the
residue if the cut contains no entire test surface. -/
theorem hit_after_cut (hs : IsPreconnected S) (meet : (S ∩ C).Nonempty)
    (small : ¬ S ⊆ U) (op : IsOpen U) (inside : closure U ⊆ C) :
    (S ∩ (C \ U)).Nonempty := by
  by_contra h
  have sub : S ∩ C ⊆ U := by
    intro x hx
    by_contra hn
    exact h ⟨x, hx.1, hx.2, hn⟩
  obtain ⟨x, hx⟩ := meet
  apply small
  apply hs.subset_of_closure_inter_subset op ⟨x, hx.1, sub hx⟩
  exact fun _ hz => sub ⟨hz.2, inside hz.1⟩

/-- Cutting by a ball with preconnected link preserves preconnectedness,
including for a thin set whose intersection with the ball is only a disk. -/
theorem connected_after_cut (hc : IsPreconnected C) (op : IsOpen U)
    (link : IsPreconnected ((C \ U) ∩ closure U)) : IsPreconnected (C \ U) := by
  apply isPreconnected_closed_iff.mpr
  intro A B ha hb cover ma mb
  have contact : ∀ P Q : Set X, IsClosed P → IsClosed Q → C \ U ⊆ P ∪ Q →
      ((C \ U) ∩ P).Nonempty → ((C \ U) ∩ Q).Nonempty →
      ¬ ((C \ U) ∩ (P ∩ Q)).Nonempty →
      (((C \ U) ∩ closure U) ∩ Q).Nonempty := by
    intro P Q hp hq cov mp mq dis
    have whole : C ⊆ (P ∪ closure U) ∪ (Q ∩ Uᶜ) := by
      intro x hx
      by_cases xu : x ∈ U
      · exact Or.inl (Or.inr (subset_closure xu))
      rcases cov ⟨hx, xu⟩ with xp | xq
      · exact Or.inl (Or.inl xp)
      · exact Or.inr ⟨xq, xu⟩
    obtain ⟨x, hx, xp⟩ := mp
    obtain ⟨y, hy, yq⟩ := mq
    obtain ⟨z, hz, hzp | hzu, hzq, hzn⟩ :=
      (isPreconnected_closed_iff.mp hc) _ _ (hp.union isClosed_closure)
        (hq.inter op.isClosed_compl) whole ⟨x, hx.1, Or.inl xp⟩ ⟨y, hy.1, yq, hy.2⟩
    · exact False.elim (dis ⟨z, ⟨hz, hzn⟩, hzp, hzq⟩)
    · exact ⟨z, ⟨⟨hz, hzn⟩, hzu⟩, hzq⟩
  by_contra h
  have mb' := contact A B ha hb cover ma mb h
  have ma' := contact B A hb ha (by rw [union_comm]; exact cover) mb ma
    (by rw [inter_comm B A]; exact h)
  obtain ⟨z, hz, zab⟩ := (isPreconnected_closed_iff.mp link) A B ha hb
    (fun _ hy => cover hy.1) ma' mb'
  exact h ⟨z, hz.1, zab⟩

/-- Three distinct past components cannot be covered by two connected tails.
The parameter K is the enlarged compact cut. -/
theorem tails_obstruction (K A B : Set X) (ha : IsPreconnected A)
    (hb : IsPreconnected B) (x y z : X) (cover : ∀ p ∈ ({x,y,z} : Set X), p ∈ A ∪ B)
    (out : Disjoint (A ∪ B) K)
    (sep : ∀ D : Set X, IsPreconnected D → Disjoint D K →
      ¬ (x ∈ D ∧ y ∈ D) ∧ ¬ (x ∈ D ∧ z ∈ D) ∧ ¬ (y ∈ D ∧ z ∈ D)) : False := by
  have ax := sep A ha (out.mono_left subset_union_left)
  have bx := sep B hb (out.mono_left subset_union_right)
  rcases cover x (by simp) with xa | xb
  · exact bx.2.2 ⟨(cover y (by simp)).resolve_left (fun ya => ax.1 ⟨xa, ya⟩),
      (cover z (by simp)).resolve_left (fun za => ax.2.1 ⟨xa, za⟩)⟩
  · exact ax.2.2 ⟨(cover y (by simp)).resolve_right (fun yb => bx.1 ⟨xb, yb⟩),
      (cover z (by simp)).resolve_right (fun zb => bx.2.1 ⟨xb, zb⟩)⟩

/-- Substitution of the two derivatives of F = 1 - 2m/r. -/
theorem radial_identity (r m m' m'' : ℝ) (hr : 0 < r) :
    (-2*m''/r + 4*m'/r^2 - 4*m/r^3)/2 + (1-(1-2*m/r))/r^2 =
      -(r/2)*(2*m''/r^2 - 4*m'/r^3) := by
  field_simp
  ring

/-- The potentially negative step-derivative terms combine with a positive sign. -/
theorem transition_sign (r F d : ℝ) (hr : 0 ≤ r) (he : r ≤ 1/50)
    (hf : F ≤ 1) (hd : 0 ≤ d) :
    0 ≤ 5*r*d/4 - F*(r*d/(1-r^2)) := by
  have rr : r^2 ≤ 1/2500 := by nlinarith
  have pos : 0 < 1-r^2 := by linarith
  have bound : 0 ≤ 5*(1-r^2)-4*F := by linarith
  field_simp
  nlinarith [mul_nonneg (mul_nonneg hr hd) bound]

/-- The ratio of derivatives of the smooth conformal switch is at least K - 1. -/
theorem switch_bound (K y : ℝ) (hk : 0 < K) (hy : 0 ≤ y) :
    K - 1 ≤ K + y^2 - 2*y^3/(K + y^2) := by
  have h : 0 < K+y^2 := by nlinarith
  have p : 2*y^3/(K+y^2) ≤ 2*y := by
    apply (div_le_iff₀ h).mpr
    nlinarith [mul_nonneg hk.le hy]
  nlinarith [sq_nonneg (y-1)]

/-- Null contraction after the conformal change, with a Hessian lower bound. -/
theorem conformal_null (R u v a b c B : ℝ) (hr : 0 ≤ R) (hu : 0 < u)
    (ha : 0 ≤ a) (hb : B*a ≤ b) (hc : -(B*v^2) ≤ c) :
    0 ≤ R + 2/u*(b*v^2 + a*c) := by
  apply add_nonneg hr
  apply mul_nonneg (div_nonneg (by norm_num) hu.le)
  nlinarith [mul_le_mul_of_nonneg_right hb (sq_nonneg v),
    mul_le_mul_of_nonneg_left hc ha]

#print axioms hit_after_cut
#print axioms connected_after_cut
#print axioms tails_obstruction
#print axioms radial_identity
#print axioms transition_sign
#print axioms switch_bound
#print axioms conformal_null

end ThreeRegions
