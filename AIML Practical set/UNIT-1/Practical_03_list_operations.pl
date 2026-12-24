% Experiment 3: Perform append, reverse, member search and list length operations
% Save as list_ops.pl
join_lists(A, B, C) :- append(A, B, C).
reverse_list(A, R) :- reverse(A, R).
search_member(X, L) :- member(X, L).
list_length(L, N) :- length(L, N).
?- join_lists([a,b], [c,d], X).
X = [a,b,c,d].
?- reverse_list([1,2,3], X).
X = [3,2,1].
?- search_member(b, [a,b,c]).
true.
?- list_length([p,q,r], N).
N = 3.
