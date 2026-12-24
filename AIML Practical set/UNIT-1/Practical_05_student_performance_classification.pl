% Experiment 5: Classify students as topper, average and fail using rule-based reasoning
% Save as performance.pl
marks(abhay, 92).
marks(riya, 68).
marks(aman, 32).
marks(neha, 49).
category(S, topper) :- marks(S, M), M >= 80.
category(S, average) :- marks(S, M), M >= 40, M < 80.
category(S, fail) :- marks(S, M), M < 40.
?- category(abhay, C).
C = topper.
?- category(aman, C).
C = fail.
?- category(riya, C).
C = average.
