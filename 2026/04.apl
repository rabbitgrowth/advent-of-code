strings ← ⊃⎕NGET'04.txt'1
group   ← {s⍴⍵↑⍨×/s←⍺,⍨⌈⍺÷⍨≢⍵}
cycles  ← {1≥≢⍉(∪~∘'? ')⍤1⍉⍵}
length  ← {⊃⍸cycles⍤group∘⍵¨⍳≢⍵}
⎕←+/length¨strings
⎕←length⊃,/strings
