strings:0:"04.txt"
batch:{n:-_-(#x)%y;(n,y)#(n*y)$x}
repeats:{*/{2>#?x^"? "}'+x}
period:{1+*&repeats'batch[x]'1+!#x}
+/period'strings
period@,/strings
