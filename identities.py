"""Local algebra checks. Python 3.12/SymPy 1.14. No numerical PDE claim."""
import sympy as s

x, y, z, p, k, a, q = s.symbols('x y z p k a q', real=True)
j = s.I
D = lambda h: s.diff(h, x)
T = lambda h: s.diff(h, y)
J = lambda h: x*T(h)-y*D(h)
M = lambda h: J(T(h))+T(J(h))
lap = lambda h: sum(s.diff(h, r, 2) for r in (x, y, z))
L = lambda h: lap(h)+2*j*p*D(h)+(k*k-p*p)*h
u = s.Function("u")(x, y, z)
assert s.expand(L(M(u))-M(L(u))) == 4*j*p*T(T(u))
V = s.exp(j*p*x)
assert s.simplify((lap(V*u)+k*k*V*u)/V-L(u)) == 0
assert s.expand(M(u)-2*J(T(u))+D(u)) == 0
print('3D differential commutator, phase conjugation and M expansion: exact')

# Generate the transmission coefficient by differentiating the test waves.
b, h = s.symbols('b h', real=True)
phi = s.exp(j*(b*x+h*y))
term = (a-1)*(D(V)*D(phi)+T(V)*T(phi))-p*p*(q-1)*V*phi
assert s.simplify(term/(V*phi)-(1-a)*p*b-p*p*(1-q)) == 0
assert s.simplify((lap(phi)+p**2*q/a*phi)/phi).subs(h**2,p**2*q/a-b**2)==0
print('bilinear transmission factor and interior test equation: exact')

d = s.Symbol('d', integer=True)
g = k*k-p*p
mass = (2*p*p+d*g)/(2*k*k)
bulk = (k*k+p*p)*mass-2*p*p
flux = d*g*g
assert s.factor(2*k*k*bulk-flux-2*(d-1)*p*p*g) == 0
for limit in ({p:0}, {k:p}, {d:1}):
    assert s.simplify((2*k*k*bulk-flux).subs(limit)) == 0
print('stress/Rellich difference: 2(d-1)p^2(kappa^2-p^2) per volume; limits agree')

# Genuine one-dimensional transmission resonance.
v = s.cos(3*x)+j*s.sin(3*x)/3
for r in (0,s.pi):
    for h in (v-s.exp(j*x), D(v-s.exp(j*x))):
        assert s.simplify(h.subs(x,r)) == 0
assert s.simplify(D(D(v))+9*v) == 0
print('one-dimensional example: both Cauchy traces and interior PDE exact')

# Dimensional check on the quantitative conclusion.
r, m, I, t = s.symbols('R m I t',positive=True)
C = 2*r*(1+k*r+4*p*r+p*p*r/k)+(2+p/k)*r
bound = 4*p**2*m**3/(g**4*I**2*C**2)
scaled = bound.xreplace({r:r*t, m:m*t**d, I:I*t**(d+2), p:p/t, k:k/t})
assert s.simplify(scaled/bound-t**d)==0
print('volume lower bound rescales by t^d')
