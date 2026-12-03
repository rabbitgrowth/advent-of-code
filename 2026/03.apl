map←⍸'#'=↑⊃⎕NGET'03.txt'1
rot←⊃,∘-⍨/
cmp←{
 ⍝ ⍺-⍵
 ⍝ | |
 ⍝ x-y
 ⍺≡⍵:0
 x←⍺+rot ⍵-⍺
 ~map∊⍨⊂x:0
 y←⍺+⍵+x-2×⍺
 map∊⍨⊂y
}
⎕←4÷⍨+/,∘.cmp⍨map
