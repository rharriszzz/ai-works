\\ PARI/GP 2.17.3. Run gp -q -f tools/bsd_389.gp
\\ Paper V, sections 1.1, 20 and 22. Numerical illustration, no new proof.
default(realprecision, 52);
e = ellinit([0,1,1,-2,0]);
f = ellinit([0,-2,0,-8,-2]);
g = ellinit([0,-4,0,-32,-16]);
p = [0,0]; q = [1,0];
u = [-2,0]; v = [4,8];
check(x, msg) = if(!x,error(msg));
check(elladd(e,p,q) == ellneg(e,u), "U must be -P-Q");
check(ellsub(e,q,ellmul(e,p,2)) == v, "V must be Q-2P");
idx = abs(matdet([-1,-2;-1,1]));
check(idx == 3, "sublattice index");
reg = matdet(ellheightmatrix(e,[p,q]));
subreg = matdet(ellheightmatrix(e,[u,v]));
check(abs(subreg/reg-idx^2) < 1e-35, "height determinant");
print("Conductor, point count modulo 3 and numerical analytic rank");
for(i=1,3,a=[e,f,g][i]; print([ellglobalred(a)[1],ellcard(a,3),ellanalyticrank(a)[1]]));
print("Regulator with P,Q = ",reg);
print("With U,V = ",subreg);
\\ Use the basis and trivial Sha in Proposition 22.1 as inputs.
arith = ellbsd(e)*reg;
analytic = lfun(e,1,2)/2;
check(abs(arith - analytic) < 1e-35, "coefficient mismatch");
print("Arithmetic prediction with |Sha|=1 = ",arith);
print("L''(E,1)/2 = ",analytic);
print("Wrong prediction if U,V are assumed to generate = ",ellbsd(e)*subreg);
print("L(F0,1) = ",lfun(f,1));
print("L'(F1,1) = ",lfun(g,1,1));
ratio = analytic * lfun(f,1)/lfun(g,1,1)^2;
print("Central quotient from derivatives = ",ratio);
for(j=1,6,s=1+10.^(-j); print("At 1 + 10^-", j, " = ",lfun(e,s)*lfun(f,s)/lfun(g,s)^2));
quit
