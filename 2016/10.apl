⎕IO←0
assert←{~⍵:⎕SIGNAL 8}
lines←⊃⎕NGET'10.txt'1
words←' '∘≠⍛⊆¨lines
mask←6=≢¨words
init ←↑mask  /words
rules←↑mask~⍛/words
values to←↓⍉⍎¨init[;1 5]
from←⍎¨rules[;1]
assert ⍋∘⍋⍛≡from
rules←rules[⍋from;]
tobot←rules[;5 10]≡¨⊂'bot'
tonum←⍎¨rules[;6 11]
nbots←1+⌈/from
bots←1↓¨((⍳nbots),to)⊂⍤⊢⌸(nbots⍴0),values
out←0⍴⍨1+⌈/tobot~⍛/⍥,tonum
move←{
 bots out←⍵
 bots←(⊂∘⍋⍛⌷)¨bots
 _←{⍵<≢bots:⎕←⍵ ⋄ 0}bots⍳⊂17 61
 full←2=≢¨bots
 chips←∊full/bots
 (full/bots)←⊂⍬
 mask←,full⌿tobot
 nums←,full⌿tonum
 bots[mask  /nums],←mask  /chips
 out [mask~⍛/nums] ←mask~⍛/chips
 bots out
}
bots out←move⍣≡bots out
⎕←×/3↑out
