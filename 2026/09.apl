pad←⊣⍪⍨⊣⍪⊣,⍨,
trim←¯1(↓⍤1)1(↓⍤1)¯1↓1∘↓
chars ←'#.|-F7LJ'
pretty←'▒·│─┌┐└┘'
costs←0 0 2 3 5 7 11 13
values←[
 0   0   0   0
 0.5 0.5 0.5 0.5
 1   1   0   0
 0   0   1   1
 0   1   0   1
 0   1   1   0
 1   0   0   1
 1   0   1   0
]
map←⌷∘values⍤0⊢chars⍳'#'pad↑⊃⎕NGET'09.txt'1
deduce←{
   0∧.=⍵: ⍵
 2=1+.=⍺:⌊⍺
 2=0+.=⍺:⌈⍺
          ⍵
}
next←{
 U D L R←⊂[1 2]⍵
 neighbours←↑[1](¯1⊖D)(1⊖U)(¯1⌽R)(1⌽L)
 neighbours deduce⍤1⊢⍵
}
deduced←trim values⍳next⍣≡map
⎕←pretty[deduced]
⎕←+/,(1+∘(+/¨)(⊂1 1000)×¯1+⍳∘⍴)⍛×costs[deduced]
