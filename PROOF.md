# Three past trapped regions preclude a general selection of a horizon by a core

## 1. Result

A closed surface means a compact surface without boundary. We use the core conditions of [2, Definition 3] and [3, Definition 1], with access through the closure of the complement. We use a quasi-local horizon in the sense of a three-dimensional submanifold foliated by closed marginally trapped surfaces, as in Definition 2 of Ashtekar and Krishnan [1], with the additional inward sign in the question. We even allow arbitrary compact connected leaves, possible ends of the foliation at boundary leaves and several components of the submanifold. The leaves need not have any prescribed expansions for the obstruction.

**Theorem.** There exists a smooth four-dimensional, globally hyperbolic, asymptotically flat, axisymmetric, nonspherical dynamical black-hole spacetime satisfying
\(\operatorname{Ric}(X,X)\geq0\) for every null vector \(X\), with a connected component \(T\) of the spacetime region swept out by closed strictly future-trapped surfaces, such that **no** core of \(T\) has a boundary which is a quasi-local horizon.

Consequently no rule using the stability operator, even supplemented with arbitrary global data, can select such a core in general. This answers the general-extension question of [1, §VII, Open Issue 12]. It leaves room for selection theorems for restricted histories. In this example three pre-existing black-hole regions are engulfed by a later collapse. We prescribe the metric and take the stress tensor to be its Einstein tensor divided by \(8\pi\), without imposing a matter equation of state. The energy requirement here is null convergence. We impose no condition of a regular untrapped past at all past times. Neither a particular matter model nor such a past condition occurs in the question.

Our signature is \((-+++)\). For a spacelike two-surface \(S\), let \(P\) be the trace of its vector second fundamental form, using the normal component of the ambient derivative. For a future null normal \(k\), the expansion is \(\theta_k=-g(P,k)\). Strict future trapping means \(P\) is past timelike. Thus for a function \(z\) increasing on future causal directions,
\[
 \Delta_S z=\operatorname{tr}_{TS}\nabla^2 z+dz(P)
\]
has a strictly negative last term on such surfaces. We always use smooth classical surfaces. A compact strictly trapped surface stays strictly trapped under sufficiently small smooth deformations by continuity on a compact set. Moving any of its points by small coordinate translations with a cutoff shows that the swept region is open, as is each of its components.

## 2. An obstruction counting the past ends

Suppose the spacetime is diffeomorphic to \(\mathbb R_t\times\mathbb R^3\). Suppose there are three disjoint bounded spatial balls \(B_i\) with disjoint closures and a number \(t_*\) such that for every \(t<t_*\)

* \(\overline T\) in that slice is contained in the union of the three balls, and
* each ball in that slice contains a whole strictly future-trapped closed surface in \(T\).

We prove the obstruction under just these assumptions.

Let \(C\) be a closed connected set meeting every closed future-trapped surface in \(T\), satisfying the boundary access condition of the question and inclusion-minimal among sets satisfying these conditions. Assume its topological boundary \(H\) is an embedded three-dimensional submanifold foliated by compact connected surfaces. In particular \(H\) is closed as a subset. A small coordinate ball at any spacetime point contains no whole closed future-trapped surface if chosen small enough. Indeed in normal coordinates take a future-increasing linear time coordinate minus the Euclidean squared coordinate norm. Its differential is past timelike after raising the index and its Hessian negative definite near the origin. The displayed Laplacian identity at a minimum gives a contradiction.

First,
\[
 \partial T\cap\operatorname{int}C=\varnothing .
\]
Otherwise remove from \(C\) an open coordinate ball centered at such a point with closure in the interior, small as above. The residue is closed and connected. In any separation the connected sphere lies in one part, and adjoining the closed ball to that part gives a separation of \(C\) into two closed sets. The hitting property persists since a connected surface missing the residue and meeting the ball has to lie entirely in it. For disconnected surfaces apply this argument to a component, each of which is itself a test surface. The old access paths persist and every new boundary point reaches \(\partial T\) by a radius. This contradicts minimality. In particular \(C\) is not all of spacetime, since \(\partial T\) is nonempty under the hypotheses.

In a chart straightening \(H\), each side lies wholly inside or wholly outside \(C\), as it is connected and avoids the boundary. Both sides cannot be inside. At a manifold edge of \(H\) the chart complement of the half-hyperplane is connected and must be outside. Hence \(C\) is either locally a closed half-space or locally just \(H\) at each boundary point. The thin points and the union of the half-space points with the interior give disjoint relatively open sets covering \(C\). Connectedness leaves two cases.

* If \(C=H\), then \(H\subset\overline T\). At any point outside \(\overline T\) we could remove an open chart ball disjoint from \(\overline T\). Its link in \(H\) is a two-sphere or a closed hemisphere, so connectedness persists by the preceding separation argument. All remaining points already had access paths, and all hits persist.
* Otherwise \(C\) is a connected manifold with boundary and is the closure of its connected interior. Indeed each boundary chart has connected interior, so distinct interior components, augmented with their adjacent boundary points, would separate \(C\). Its interior meets \(T\) by density and openness, and avoids \(\partial T\), hence is contained in \(T\). Again \(C\subset\overline T\).

There is **one connected component** \(H_0\) of \(H\) meeting all three past balls at every \(t<t_*\). This follows immediately in the thin case. In the solid case the exterior of the three closed past balls at these times belongs to one connected component \(D\) of the complement of \(C\). From a point of \(C\) on a trapped surface in each ball, take a path in the slice out of that ball to the exterior, avoiding the other two balls. The last point of \(C\) on this path belongs to \(H\cap\partial D\) in the chosen ball.

All such points lie in a single component of \(H\). Otherwise join two such points on different components by a path through \(\operatorname{int} C\) and return via \(D\), using short transverse segments at the endpoints. Local half-space charts ensure the outside collar there lies in \(D\). The loop crosses a chosen component \(J\) of \(H\) exactly once. To see the impossibility explicitly, put
\[
 d(x)=\frac{\operatorname{dist}(x,J)}
 {\operatorname{dist}(x,J)+\operatorname{dist}(x,H\setminus J)}
\]
using Euclidean distance in the global coordinates. Both sets are disjoint and closed since manifold components are open in \(H\). The circle-valued map equal to \(\exp(i\pi d)\) on \(C\) and \(\exp(-i\pi d)\) outside is continuous since \(d\) is zero or one on \(H\). The image loop passes through \(1\) just once, from one open semicircle to the other there. Its winding number is \(1\) or \(-1\) by lifting the argument away from \(1\). This contradicts contractibility of the ambient space.

We recall the compact-leaf fact used next, including its proof. A connected smooth three-manifold foliated in codimension one by compact connected leaves cannot have three sequences escaping all compact sets, separated from one another in the sense that no connected subset of the complement of one fixed compact set meets two sequences, all three sequences being disjoint from that compact set. Pass if necessary to a connected component of its transverse orientation double cover. This is a proper surjection, the lifted leaves are still compact, and any three such sequences lift with the same separation property. Boundary leaves, if present, are treated with one-sided intervals. In fact the leaf directions are tangent to the manifold boundary there, since the leaves have no boundary.

In the transversely oriented case every return germ along a loop in a leaf on a small transverse interval is increasing and fixes the base point. If it moves arbitrarily close points, start with one such point and iterate the germ or its inverse toward the base point. More precisely choose the direction that decreases distance to the base point. Monotonicity keeps the iterates in the initial interval and they are distinct by injectivity. They lie in a single leaf and accumulate in the transverse interval, impossible for a compact leaf. A compact leaf is embedded, and its intersections with a compact transverse subinterval are closed and discrete. Thus all return germs are identities.

Here are details that turn those germ statements into a product neighborhood. Use the flow of a smooth transverse field to form a collar of a compact leaf \(S\), and project onto \(S\) along the flow. For small collar width the plaques are graphs locally over \(S\). Cover \(S\) by finitely many small geodesically convex balls with connected pairwise overlaps, each with closure in a graph chart. Such balls can be taken smaller than a common convexity and injectivity radius on the compact Riemannian leaf. For each center fix a path on \(S\) from a common base point. Transport a small transverse parameter along this path using the plaque charts, then extend the resulting plaque over the whole ball, shrinking the parameter interval as needed. On each overlap pick one point. The two values there agree for all sufficiently small parameters by the identity return germ around the two paths to that point. There are only finitely many comparisons. The values then agree over the connected overlap by local uniqueness of the plaque through each point and continuity. The resulting compact graphs are open and closed in their respective leaves and thus whole leaves. They vary smoothly with nonzero transverse derivative by the graph charts and transport along paths. This gives arbitrarily small saturated product neighborhoods.

The quotient by leaves is therefore a connected second countable Hausdorff one-manifold, possibly with boundary. The projection is open, and distinct compact leaves can be separated by shrinking their saturated neighborhoods inside disjoint open sets. The projection is proper, since a compact subset of the quotient is covered by finitely many small intervals with compact closed product preimages. For clarity, a connected such one-manifold is an interval or a circle. One sees this by choosing a smooth length metric, starting at an interior point and following unit speed in both directions until boundary or failure to extend. A repeated point closes a circle, since opposite tangent directions at a return would force reversal with zero speed at the midpoint by uniqueness. Otherwise the image is an interval open in the manifold including any boundary endpoints reached. It is also relatively closed, since near any missing limit point a trajectory entering a smaller arclength chart can be continued in one direction to that point inside the chart. Connectedness gives the classification. A compact set in the quotient can thus be enlarged to a compact interval, or the whole circle, leaving at most two connected tails. Each tail has connected preimage by the local product description with connected fibers. This proves the compact-leaf fact.

Apply it to \(H_0\), taking the compact set
\[
 H_0\cap\bigl(\{t_*-1\}\times\textstyle\bigcup_i\overline B_i\bigr).
\]
This is the whole slice of \(H_0\) at that time since \(H_0\subset\overline T\), and \(H_0\) is closed in spacetime. Points chosen in each of the three balls at times \(t_*-2-n\), \(n=1,2,\ldots\), escape every compact set. The sequences are separated from each other below the cut. Even if a sequence visits several components there, each connected subset of the cut complement meeting it stays below the cut and in its own ball. The two connected tails cannot carry all three sequences. This proves the obstruction.

## 3. Radial building blocks

We construct a spacetime realizing the hypotheses. Write \(d\Omega^2\) for the unit round metric. The radial pieces use the advanced form
\[
 h=-A(r)^2F(v,r)\,dv^2+2A(r)\,dv\,dr+r^2d\Omega^2,\qquad
 F=1-2m/r,\quad A>0 .
\]
The future null directions on symmetry spheres are \(-\partial_r\) and \(\partial_v+(AF/2)\partial_r\). Their expansions are \(-2/r\) and \(AF/r\) since the area element scales as \(r^2\). Thus \(F<0\) gives strict trapping.

For the null convergence checks put
\[
 \rho=2m_r/r^2,\qquad
 E=\tfrac12 F_{rr}+(1-F)/r^2=-r\rho_r/2,\qquad
 D=E+F A''/A+(\tfrac32 F_r+F/r)A'/A.
\]
If \(A\) is constant, null convergence follows from \(m_v\geq0\) and \(E\geq0\), irrespective of the sign of \(F\). In a static region with \(F>0\) it follows from \(A'\geq0\) and \(D\geq0\).

To verify these formulas let \(b\) be the two-dimensional \(v,r\) metric and \(\gamma=d\Omega^2\). The angular connection terms beyond those of \(b,\gamma\) are \(\Gamma^a_{ij}=-r b^{ar}\gamma_{ij}\) and \(\Gamma^i_{aj}=\delta^i_j\,\partial_a r/r\), where lower-case Latin indices from the beginning of the alphabet are base indices and \(i,j\) are angular. Contracting them gives
\[
 \operatorname{Ric}_{ab}=\tfrac12 R_b b_{ab}-2(\nabla_b^2r)_{ab}/r,\qquad
 \operatorname{Ric}_{ij}=(1-F-r\Delta_b r)\gamma_{ij}
\]
with zero mixed terms. For constant \(A\), \(R_b=-F_{rr}\), \(\nabla_b^2r=(F_r b+AF_v\,dv^2)/2\). For a null \(X\), writing \(w=r^2\gamma(X_{\rm ang},X_{\rm ang})\), the contraction is \(Ew+2A m_v(X^v)^2/r^2\). In a static positive-\(F\) region set \(ds=dv-dr/(AF)\), so \(b=-A^2F ds^2+dr^2/F\). The base scalar curvature is \(-F_{rr}-3F_r A'/A-2F A''/A\), and the diagonal entries of \(\nabla_b^2 r\) in the unit time and radial frame are \(-F_r/2-F A'/A,\ F_r/2\). These follow by differentiating the two diagonal metric entries. The null contraction becomes \(Dw+2F(A'/A)(X^{\hat r})^2/r\), as claimed.

Let \(\sigma\) be a smooth increasing step, zero for \(x\leq0\), one for \(x\geq1\), strictly increasing in between. For example normalize the integral of the bump \(\exp[-1/(x(1-x))]\) on \((0,1)\) extended by zero. Set
\[
 e=1/100,\quad p=10^{-6},\quad \chi(r)=\sigma((r-e)/e).
\]
In a first, concentric construction put \(A(0)=1\), \(A'/A=(1-\chi)r/(1-r^2)\) up to \(2e\) and zero thereafter. Define the two profiles
\[
 \begin{split}
 P_0(r)&=1-(1-p)\sigma((r-2e)/e)-p\,\sigma(r-R),\\
 P_1(r)&=1-\sigma(r-3),\\
 \rho_j(r)&=(3-5\chi(r)/2)P_j(r),\quad
 2m_j(r)=\int_0^r s^2\rho_j(s)\,ds .
 \end{split}
\]
Choose \(4<R<500\) so the total masses agree. Indeed \(2m_1\) at the end of its support lies between \(27/6\) and \(4^3/6+(3e)^3\). At \(R=4\) the initial total doubled mass is at most \((3e)^3+p\,5^3/6\), and at \(R=500\) at least \(p\,500^3/6\). Continuity gives the choice. We have \(m_1\geq m_0\) pointwise because the density difference goes from nonnegative to nonpositive with just one sign change. Write \(F_j=1-2m_j/r\). Then \(F_0>0\) everywhere. Up to \(3e\) use \(2m_0/r\leq r^2\), and from \(3e\) to \(R+1\) use
\[
 2m_0/r\leq(3e)^3/r+p r^2/6<1.
\]
Beyond that the quotient decreases. On \([13/5,3]\), \(F_1\leq1-r^2/6<0\).

Take \(m=m_0+\sigma(v)(m_1-m_0)\). Outside \(2e\), \(A\) is constant, \(m_v\geq0\), and the density is nonincreasing in \(r\) at fixed \(v\). Inside \(2e\) the metric is static with \(1-r^2\leq F\leq1\), \(F_r\geq-3r\). Put \(\beta=A'/A\). In \(D\), using \(A''/A=\beta'+\beta^2\), the terms involving \(\chi'\) sum to
\[
 r\chi'\bigl(5/4-F/(1-r^2)\bigr)\geq0.
\]
The rest is nonnegative since \((1-\chi)(1+r^2)/(1-r^2)^2\geq0\) and \(3F_r/2+F/r>0\). Thus null convergence holds everywhere.

Use the global time parameter
\[
 t=v-h_0(r),\qquad h_0(r)=\int_0^r(A F_0)^{-1}\,ds ,
\]
where the integrand is evaluated at \(s\). Its differential is timelike since the inverse squared norm is \(-2h_0'/A+F(h_0')^2\leq-h_0'/A<0\). It increases to the future. For \(r<e\) the metric is exactly
\[
 -dt^2+\frac{dr^2}{1-r^2}+r^2d\Omega^2 ,
\]
a static cylinder over part of the unit three-sphere, with \(r=\sin(\text{geodesic radius})\). For \(r>R+1\) it is a fixed Schwarzschild exterior, with a constant rescaling of the clock.

## 4. Three regular inner regions

Set \(a=e/100\). In the static central ball choose three centers along one geodesic at signed distances \(-e/2,0,e/2\) from the original center. About each use the areal radius \(q\), the sine of distance in the round spatial three-sphere. The balls \(q<4a\), denoted \(B_i\), have disjoint closures in \(r<e\). Replace each by the same smooth time-independent advanced metric of §3, using \(q\) in place of \(r\) and a local advanced coordinate \(v_c\). The coefficients will agree with the unchanged metric in a collar.

Write
\[
 \lambda(q)=\sigma((q-a)/a),\quad \zeta(q)=1-\sigma((q-2a)/a),\quad
 \mu(y)=\frac{\int_0^y s^2(1-\sigma(2s-1))\,ds}
 {\int_0^1 s^2(1-\sigma(2s-1))\,ds}\quad(y\geq0).
\]
For sufficiently small \(\delta>0\) take
\[
 m_c=q^3/2+\delta\mu(q/\delta)\zeta(q),\quad F_c=1-2m_c/q,\qquad
 A_c'/A_c=\lambda(q)q/(1-q^2),
\]
normalizing \(A_c=(1-q^2)^{-1/2}\) for \(q\geq2a\).

For \(q\leq a\) the lapse coefficient \(A_c\) is constant and the density \(2m_c'/q^2\) is nonincreasing, giving null convergence even across the zeros of \(F_c\). For \(a\leq q\leq2a\), choose \(\delta<a/100\). Here \(F_c>9/10\), \(F_c'\geq-2q\), \(E=0\), \(A_c',A_c''\geq0\), and \(3F_c'/2+F_c/q>0\). On \(2a\leq q\leq3a\) the coefficients converge with two derivatives uniformly to those of the static round cylinder as \(\delta\downarrow0\), since \(\mu=1\) there. In the limit \(F>0\), \(D=2\) and \(A'>0\) throughout this compact annulus. Thus for all sufficiently small positive \(\delta\) both tests remain satisfied. Beyond \(3a\) the match is exact. Near zero \(F_c=1-cq^2\) with a positive finite constant \(c\).

Since \(F_c(\delta)=-1-\delta^2\), the \(q=\delta\) spheres are strictly trapped. There is a simple outer zero \(q_+\in(\delta,3\delta)\) with \(F_c>0\) outside it in the ball. Indeed up to \(a\) for \(q\geq\delta\), \(F_c=1-q^2-2\delta/q\), increasing on \([\delta,3\delta]\) and positive from \(3\delta\) to \(a\). Choose
\[
 v_c=t+h_c(q)
\]
with \(h_c'>0\), \(F_c A_c h_c'\leq1\), \(h_c'=1/(A_c F_c)\) near zero and for \(q\geq3a\). This is possible by smoothly interpolating between \(1/A_c\) and \(1/(A_c F_c)\) only on positive-\(F_c\) regions and using \(1/A_c\) across all zeros, since \(F_c\leq1\). The differential \(dt\) remains timelike. Near the center the metric becomes
\(-A_c^2(1-cq^2)dt^2+dq^2/(1-cq^2)+q^2d\Omega^2\), smooth in spatial Cartesian coordinates. In the matching collar the common time is exactly the static product time, so all pieces glue smoothly.

We now have a smooth metric \(h\) on \(\mathbb R\times\mathbb R^3\) with temporal parameter \(t\). Its slices are Cauchy. On compact spatial sets the coordinate speeds of future causal curves parametrized by \(t\) are bounded on every bounded time interval by compactness of the normalized causal cones. In the fixed asymptotic Schwarzschild chart the speeds are bounded uniformly outside a large ball. Hence a finite temporal endpoint gives a spatial limit and the curve could be extended. This argument also applies to every smooth positive conformal rescaling below.

## 5. Connecting the trapped surfaces

A final conformal contraction will be supported strictly inside the newly formed outer trapped shell. Fix \(b=29/10\), and on \(r<b\) use \(\tau=t-\psi(r)\), with \(\psi=0\) for \(r\leq13/5\), smooth nonnegative and nondecreasing, and equal to \(-\log(b-r)\) near \(b\). For instance multiply the logarithmic expression by a step rising from zero to one between \(13/5\) and \(14/5\). Only the part with \(\tau>2\) will be used. There \(t>2\), and outside the central ball \(v=t+h_0>1\), so the coefficients are those of the final time-independent configuration. On the annulus \(13/5\leq r\leq b\), \(dr\) is timelike with \(dr(X)<0\) on future causal vectors \(X\ne0\), since \(F_1<0\) and the ingoing null direction decreases \(r\). Thus \(d\tau\) is timelike and future-increasing throughout the active region.

There is a finite constant \(B\) such that on this region
\[
 |(\nabla_h^2\tau)(X,X)|\leq B\,d\tau(X)^2
\]
for all null \(X\). Normalize \(dt(X)=1\). On compact spatial subregions away from \(b\) use the time-independent coefficients, compact normalized cones and \(d\tau(X)\geq1\). Near \(b\), \(-dr(X)\) is uniformly bounded below by a positive constant and all coordinate Hessians of \(r,t\) on these vectors stay bounded. The Hessian of \(\tau\) is the Hessian of \(t\) minus \(\psi'\nabla_h^2r+\psi''dr\otimes dr\). Since \(\psi'=1/(b-r)\) and \(\psi''=(\psi')^2\), the claimed bound follows.

Define
\[
 f(s)=\begin{cases}
 \exp(Ks-1/s)&s>0,\\
 0&s\leq0,
 \end{cases}
 \qquad
 u=1+f(\tau-2),\qquad g=u^{-2}h ,
\]
extending \(u=1\) for \(r\geq b\). This is smooth because at every finite \(t\) a neighborhood of \(r=b\) has \(u=1\). For \(s>0\), \(y=1/s\),
\[
 \frac{f''}{f'}=K+y^2-\frac{2y^3}{K+y^2}\geq K+y^2-2y\geq K-1.
\]
Take \(K>B+1\). Then \((\nabla_h^2u)(X,X)\geq0\) for null \(X\). In four dimensions the null contraction of the conformal Ricci formula gives
\[
 \operatorname{Ric}_g(X,X)=\operatorname{Ric}_h(X,X)+2u^{-1}(\nabla_h^2u)(X,X)\geq0 .
\]
Indeed the change of connection is
\(-u^{-1}(du(V)W+du(W)V-h(V,W)\operatorname{grad}_h u)\) on \(V,W\). Contracting its derivative and quadratic terms gives \(2u^{-1}\nabla_h^2u\) plus
\((u^{-1}\Delta_h u-3u^{-2}|du|_h^2)h\). Terms proportional to \(h\) vanish on null vectors.

For any fixed surface and the same null normal \(k\), the area element changes by \(u^{-2}\), so
\(\theta^g_k=\theta^h_k-2k(\log u)\). Thus the \(q=\delta\) spheres at fixed \(t\) stay strictly trapped for every \(t\). At time \(t=3\) all points of the closed central ball \(r\leq e\) are on strictly trapped surfaces if \(K\) is large enough. To see this choose spatial coordinates \(x=r\omega\) in \(r<2e\) with \(\omega\) a Euclidean unit vector, continued through the replacements in the original smooth chart. For each \(|x|\leq e\) take the Euclidean sphere of radius \(e/4\) through \(x\) with center \(x+(e/4,0,0)\). These lie on a spacelike slice and form a smooth compact parameter family. Both expansions in \(h\) with \(dt(k)=1\) are bounded above uniformly by some number \(M\) independent of \(K\). On these spheres \(2k(\log u)=2(K+1)\exp(K-1)/(1+\exp(K-1))\), exceeding \(M\) for large \(K\). This proves the assertion. The central ball and all three cylinders of trapped spheres therefore belong to one swept component \(T\).

## 6. Past confinement

For the original radial piece put \(t_*=-h_0(R+1)-2\). At \(t<t_*\) the region \(r\leq R+1\) outside the replacements has \(v<0\), and farther out the metric is always unchanged. Off the three inner closed balls \(q\leq q_+\), define a static time coordinate \(s=t\) outside the replacements and
\[
 s=t+d(q),\qquad d'=h_c'-1/(A_c F_c),\quad d(3a)=0
\]
inside them. Thus \(d=0\) in the matching collars, \(d\geq0\), and \(d\) tends to positive infinity as \(q\downarrow q_+\) by the simple zero. In the region \(s<t_*\), necessarily \(t<t_*\), the metric is static in \(s\), with zero shift and positive lapse by construction.

If a closed strictly trapped surface had a point at \(t<t_*\) outside all three \(q<3a\) balls, then \(s\) on its part exterior to the three \(q_+\) spheres would attain a minimum less than \(t_*\). Compactness and divergence of \(s\) toward the omitted spheres guarantee attainment. At this minimum its tangent plane is tangent to a static slice. The Hessian of \(s\) on that plane is zero, since the spatial coefficients are independent of \(s\) and there is no shift. The Laplacian identity of §1 contradicts the minimum. Hence for \(t<t_*\) even \(\overline T\) is confined to the union of the three \(q\leq3a\) balls, strictly inside \(B_i\). Each contains its own trapped sphere in \(T\) at every time. The hypotheses of §2 have now been verified.

## 7. Black-hole character and symmetries

The metric is exactly Schwarzschild beyond a fixed radius, so it has the usual asymptotically flat end with future null infinity. Outgoing radial light rays sufficiently far out reach it, as seen directly by integrating \(dv/dr=2/(AF)\) there. At \(r=b\), \(t>2\), all future causal directions strictly decrease \(r\), and \(t\) increases. Thus the nonempty region \(t>2,\ r<b\) cannot communicate with future null infinity. This is a black hole in the causal sense as well. Future causal curves from the earlier regions \(q<q_+\) likewise cannot cross the null cylinders \(q=q_+\) outwards. For example, along future causal curves near each cylinder one has \(dv_c\geq0\), \(dq\leq (A_c F_c/2)dv_c\) from the radial metric and the ingoing direction. The zero of \(F_c\) and local uniqueness for the radial comparison equation prevent outward crossing. Conformal rescaling preserves these causal cones.

Rotations about the common axis of the centers act by isometries. We verify that a hidden spherical symmetry cannot exist. At early times take the connected open part of the central static round cylinder outside the three closed \(q\leq3a\) balls. The unique unit future field spanning the zero eigenspace of the Ricci endomorphism is \(\partial_t\) there. Every Killing field must commute with it. The mixed Killing equations imply that its time component is constant, and its spatial part is a local Killing field of the unit three-sphere. Such a field is the restriction of a skew linear map on \(\mathbb R^4\). Indeed the skew maps realize all possible values and skew covariant derivatives at any point, and a Killing field with zero such data vanishes along geodesics from that point by the Jacobi equation for isometric variations. Propagation by overlapping normal neighborhoods gives uniqueness on a connected domain.

Each \(q=3a\) sphere in this early cylinder is preserved infinitesimally. To check the geometric distinction at its inner edge, the scalar curvature is exactly \(6\) outside but cannot be identically \(6\) on any inside interval ending at \(3a\). On \(2a<q<3a\), \(A_c\) agrees with the round-cylinder coefficient. From §3 the scalar curvature is
\[
 R_b+2(1-F_c)/q^2-4(F_c'+F_c A_c'/A_c)/q .
\]
Its difference from \(6\) is a homogeneous linear ordinary differential expression in \(F_c-(1-q^2)\) with leading coefficient \(-1\) at the second derivative. The difference of the two metric coefficients and its derivative vanish at \(3a\). Uniqueness would force the coefficients to coincide on that interval, contrary to \(\zeta>0\). Thus these spheres are locally the outer boundary of the nonconstant-curvature region, equivalently the inner boundary of the exterior open set of scalar curvature constantly \(6\). A local isometry flow must be tangent there. More explicitly, a transverse flow at a point would sweep a neighborhood of a disk of the sphere with constant scalar curvature, which is impossible.

A skew map tangent to the geodesic sphere around a unit center vector \(z\) must annihilate \(z\), since the scalar product with \(z\) is constant on the sphere and its points span \(\mathbb R^4\). Two distinct nonantipodal centers therefore leave at most a one-dimensional spatial Killing algebra. With the constant time component the total dimension is at most two, since a Killing field vanishing on an open set vanishes everywhere by the same geodesic argument. This excludes spherical symmetry.

In fact no time translation extends. Subtracting a multiple of the global axial field leaves only a multiple of \(\partial_t\) on the early open set. By uniqueness it equals that same multiple in the connected early static exterior and then on \(r>R+1\) for all time. On \(r>b\) it commutes with all spherical rotation fields since their commutators are Killing and vanish on \(r>R+1\). It is therefore radial in the spacetime sense, and the angular Killing equations force its radial component to vanish. The \(rr\) and \(vr\) equations successively make the remaining coefficient of \(\partial_v\) independent of \(r\) and \(v\). The \(vv\) equation forces that constant to vanish because \(m_v>0\) somewhere with \(r>b\). The geometry is genuinely dynamical.

This completes the counterexample. The obstruction arises before any leafwise variation calculation. A foliation by compact leaves cannot have the required global shape, even if the marginality and stability conditions are dropped. A construction allowing a branched merger or a jump without a smooth foliated boundary would change the requested horizon.

## References

1. A. Ashtekar and B. Krishnan, *Quasi-Local Black Hole Horizons: Recent Advances*, [arXiv:2502.11825](https://arxiv.org/abs/2502.11825), Definition 2 and Open Issue 12.
2. I. Bengtsson and J. M. M. Senovilla, *The region with trapped surfaces in spherical symmetry, its core, and their boundaries*, [arXiv:1009.0225](https://arxiv.org/abs/1009.0225), §11, Definition 3.
3. J. M. M. Senovilla, *On the stability operator for MOTS and the ‘core’ of Black Holes*, [arXiv:1210.3731](https://arxiv.org/abs/1210.3731).
