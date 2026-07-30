lines:0:"08.txt"
digits:!/2#,,/$!10
starts:{y~(#y)#x}
rotate:{x@(#x)!(!#x)-y}
screen:6 50#0
update:{(a;b):.digits y
        :[starts[y;"rect"         ];.[x;!'b,a;:;1]
          starts[y;"rotate row"   ]; @[ x;a;rotate;b]
          starts[y;"rotate column"];+@[+x;a;rotate;b]]}
screen:screen update/lines
+//screen
`0:" #"screen
