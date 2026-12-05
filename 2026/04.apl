strings ← ⊃⎕NGET'04.txt'1
group   ← {(⍺,⍨⌈⍺÷⍨≢⍵)⍴⍵,⍺⍴''}
cycles  ← {1≥≢⍉(∪~∘'? ')⍤1⍉⍵}
length  ← {⊃⍸cycles⍤group∘⍵¨⍳≢⍵}
⎕←+/length¨strings
⎕←length⊃,/strings
