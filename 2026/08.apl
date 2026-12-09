values←(⊃∘⌽' '∘≠⊆⊢)¨⊃⎕NGET'08.txt'1
seed←⊃values
start length←⍎¨1↓values
copy←{⍵,⌽⍺↑(⍺-1)↓⍵}
find←{
 ⍺←1
 new←⍺ copy ⍵
 password←length↑(start-1)↓new
 password∧.≠' ':password
 (⍺+1)∇new
}
⎕←find seed
