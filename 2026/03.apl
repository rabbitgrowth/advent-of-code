points   ← 1 0J1+.×⍉↑⍸'#'=↑⊃⎕NGET'03.txt'1
side     ← ∘.-⍨points
adjacent ← points+⍤1⊢side×0J1
opposite ← side+adjacent
nonzero  ← ∘.≠⍨⍳≢points
square   ← nonzero∧⊃adjacent opposite∧.∊⊂points
straight ← (0∊9 11∘○)¨side
count    ← 4÷⍨+/∘,
⎕←count square∧straight
⎕←count square
