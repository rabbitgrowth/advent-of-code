map←⍸'#'=↑⊃⎕NGET'03.txt'1
rot←⊃,∘-⍨/
cmp←{
 A←⍺
 B←⍵
 A≡B:0
 C←A+rot B-A
 ~map∊⍨⊂C:0
 D←A+B+C-2×A
 map∊⍨⊂D
}
⎕←4÷⍨+/,∘.cmp⍨map
