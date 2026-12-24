% Experiment 11: Represent a Map-Coloring problem as a CSP and solve it using backtracking
% Save as map_color.pl
colors([red,green,blue]).
adjacent(a,b). adjacent(a,c). adjacent(b,c).
adjacent(b,d). adjacent(c,d).
different(A,B) :- adjacent(A,B); adjacent(B,A).
coloring(A,B,C,D) :-
    colors(Colors),
    member(A,Colors), member(B,Colors),
    member(C,Colors), member(D,Colors),
    A \= B, A \= C, B \= C, B \= D, C \= D.
?- coloring(A,B,C,D).
A = red, B = green, C = blue, D = red ;
...
