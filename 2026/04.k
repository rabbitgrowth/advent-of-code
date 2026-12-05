strings:0:"04.txt"
group:{n:-_-(#x)%y;(n,y)#(n*y)$x}
cycles:{*/{2>#?x^"? "}'+x}
length:{1+*&cycles'group[x]'1+!#x}
+/length'strings
length@,/strings
