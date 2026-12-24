% Experiment 1: Create a simple Knowledge Base using facts, predicates, clauses and goals
% Save as student_course.pl
student(abhay).
student(riya).
student(aman).
course(ai).
course(java).
course(dbms).
enrolled(abhay, ai).
enrolled(abhay, java).
enrolled(riya, dbms).
enrolled(aman, ai).
takes_ai(X) :- enrolled(X, ai).
?- enrolled(abhay, Course).
Course = ai ;
Course = java.
?- takes_ai(Who).
Who = abhay ;
Who = aman.
