edges   ← ⍉⍛∨ (,⍨⌈/∘⍴)⍛↑ ⍸⍣¯1 ⊂∘⍋⍛⌷ ⊃,/{⊃,¨/⍎¨'-'(≠⊆⊢)⍵}¨ ⊃⎕NGET'06.txt'1
corners ← ⍸2=+/edges
inf     ← ¯2++/⍴edges
dists   ← (⊃⍳⍤≢(⊢⌊⌷⍤1∘.+⌷)/⍤,⊂) (∘.≠⍨⍳≢edges)×inf 1[1+edges]
middle  ← ⍸(1=∘≢inf~⍨∪)¨↓ dists[;corners]
⎕←middle
