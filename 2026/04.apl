strings ← ⊃⎕NGET'04.txt'1
batch   ← {s⍴⍵↑⍨×/s←⍺,⍨⌈⍺÷⍨≢⍵}
repeats ← {∧/(1≥∘≢'? '~⍨∪)¨↓⍉⍵}
period  ← {⊃⍸repeats⍤batch∘⍵¨⍳≢⍵}
⎕←+/period¨strings
⎕←period⊃,/strings
