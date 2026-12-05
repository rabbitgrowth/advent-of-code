strings ← ⊃⎕NGET'04.txt'1
batch   ← {s⍴⍵↑⍨×/s←⍺,⍨⌈⍺÷⍨≢⍵}
repeats ← {∧/(1≥∘≢'? '~⍨∪)¨↓⍉⍵}
period  ← {⍺←1 ⋄ repeats ⍺ batch ⍵:⍺ ⋄ (1+⍺)∇⍵}
⎕←+/period¨strings
⎕←period⊃,/strings
