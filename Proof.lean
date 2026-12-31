-- Orbits in the Poincare section. Coordinates are multiplied by 2^m.
def sectionSteps : Nat → Int × Int → Int × Int
  | 0, q => q
  | n+1, q => sectionSteps n (2*q.1, q.2/2)

theorem saddle (m : Nat) (x y : Int) :
    sectionSteps m (x,2^m*y)=(2^m*x,y) := by
  induction m generalizing x y with
  | zero => simp [sectionSteps]
  | succ m ih =>
    rw [sectionSteps, Int.pow_succ]
    rw [show 2^m * 2 * y / 2 = 2^m * y by
      rw [Int.mul_right_comm]; omega, ih]
    simp [Int.mul_assoc]

def nonlinear (p : Int) (q : Int × Int) :=
  ((q.1-p)^2-q.2+2, p+(q.1-p))

theorem returnLoop (m : Nat) :
    nonlinear (2^m) (sectionSteps m (1,2^m))=(1,2^m) := by
  have a := saddle m 1 1
  simp only [Int.mul_one] at a
  rw [a]
  simp [nonlinear]
#print axioms saddle
#print axioms returnLoop
