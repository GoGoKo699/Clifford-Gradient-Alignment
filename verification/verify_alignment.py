#!/usr/bin/env python3
"""Finite checks for Clifford gradient alignment (Python >= 3.10; stdlib only).

Enumeration and numerical checks corroborate the stated identities on small
instances. They do not prove the general theorem or complexity reductions.
"""
from collections import Counter
from itertools import combinations, permutations
import math
import random


def pairs(n):
    return list(combinations(range(n), 2))


def submasks(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s - 1) & mask


def gl_columns(n):
    """Each invertible GF(2) matrix as its independent column masks."""
    def extend(cols, span):
        if len(cols) == n:
            yield tuple(cols)
            return
        for v in range(1, 1 << n):
            if v not in span:
                yield from extend(cols + [v], span | {x ^ v for x in span})
    yield from extend([], {0})


def signed_masks(cols, allowed, edges):
    heavy = sum(1 << i for i, v in enumerate(cols) if v in allowed)
    light = sum(1 << k for k, (i, j) in enumerate(edges)
                if cols[i] ^ cols[j] in allowed)
    return heavy, light


def blocks(n, q):
    return tuple(tuple(range(i, min(i + q, n))) for i in range(0, n, q))


def tangent_sets(layout):
    singles = {1 << i for block in layout for i in block}
    edges = {(1 << i) ^ (1 << j)
             for block in layout for i, j in zip(block, block[1:])}
    return singles | edges


def graph_adj(n, edges, mask):
    adj = [set() for _ in range(n)]
    for k, (i, j) in enumerate(edges):
        if mask & (1 << k):
            adj[i].add(j)
            adj[j].add(i)
    return adj


def components(adj):
    unseen = set(range(len(adj)))
    out = []
    while unseen:
        todo = [min(unseen)]
        comp = set(todo)
        while todo:
            for v in adj[todo.pop()]:
                if v not in comp:
                    comp.add(v)
                    todo.append(v)
        unseen -= comp
        out.append(comp)
    return out


def is_linear_forest(adj):
    return (all(len(x) <= 2 for x in adj)
            and all(sum(len(adj[v]) for v in comp) == 2*(len(comp)-1)
                    for comp in components(adj)))


def fit_sizes(sizes, capacities):
    """Independent exact integer packing check, including isolated vertices."""
    sizes = sorted(sizes, reverse=True)
    def fits(k, caps):
        if k == len(sizes):
            return all(c == 0 for c in caps)
        s = sizes[k]
        for i, c in enumerate(caps):
            if c < s or c in caps[:i]:
                continue
            remaining = caps[:]
            remaining[i] -= s
            if fits(k+1, remaining):
                return True
        return False
    return fits(0, list(capacities))


def rounded_permutation(cols, layout, edges, heavy, light):
    """Independently build one permutation preserving all potential good edges."""
    n = len(cols)
    good = sum(1 << k for k,(i,j) in enumerate(edges)
               if (light >> k)&1 and (heavy >> i)&(heavy >> j)&1)
    adj = graph_adj(n, edges, good)
    assert is_linear_forest(adj), (cols, layout, good)
    assignment = {}
    assigned_slots = set()
    for block in layout:
        allowed_block = tangent_sets((block,))
        verts = {i for i in range(n) if cols[i] in allowed_block}
        assert len(verts) <= len(block), (cols, block, verts)
        assert all(adj[i] <= verts for i in verts)
        paths = []
        todo = verts.copy()
        while todo:
            start = min(i for i in todo if len(adj[i]) <= 1)
            path = [start]
            prev, cur = None, start
            while True:
                next_vertices = adj[cur] - ({prev} if prev is not None else set())
                if not next_vertices:
                    break
                assert len(next_vertices) == 1
                prev, cur = cur, next(iter(next_vertices))
                path.append(cur)
            assert set(path) <= todo
            todo -= set(path)
            paths.extend(path)
        for i, slot in zip(paths, block):
            assignment[i] = slot
            assigned_slots.add(slot)
    for i, slot in zip(sorted(set(range(n)) - set(assignment)),
                       sorted(set(range(n)) - assigned_slots)):
        assignment[i] = slot
    assert len(assignment) == n and len(set(assignment.values())) == n
    perm_cols = tuple(1 << assignment[i] for i in range(n))
    h2, l2 = signed_masks(perm_cols, tangent_sets(layout), edges)
    assert h2 == (1 << n) - 1
    assert l2 & good == good, (cols, layout, good, l2)
    # Every lost matched light edge touches at least one missed heavy.
    for k,(i,j) in enumerate(edges):
        if (light & ~l2) >> k & 1:
            assert not ((heavy >> i)&(heavy >> j)&1)
    return perm_cols


def weighted_reward(h, l, graph, heavy_squares, light_squares):
    return (sum(w for i,w in enumerate(heavy_squares) if h >> i & 1)
            + sum(w for k,w in enumerate(light_squares) if (l & graph) >> k & 1))


def finite_alignment():
    gl_checks = 0
    graph_checks = 0
    forest_checks = 0
    counts = []
    for n in range(1,5):
        edges = pairs(n)
        G = list(gl_columns(n))
        expected = math.prod((1 << n) - (1 << k) for k in range(n))
        assert len(G) == expected == len(set(G))
        layouts = tuple(dict.fromkeys(blocks(n,q) for q in (1,2,3,n)))
        perms = [tuple(1 << p for p in perm) for perm in permutations(range(n))]
        for layout in layouts:
            allowed = tangent_sets(layout)
            # All GL matrices checked for structural rounding; dedup masks only
            # after that independent per-matrix check.
            patterns = set()
            for cols in G:
                h,l = signed_masks(cols, allowed, edges)
                rounded_permutation(cols, layout, edges, h, l)
                patterns.add((h,l))
                gl_checks += 1
            perm_edges = {signed_masks(cols, allowed, edges)[1] for cols in perms}
            # Independent combinatorial characterization: enumerate subgraphs
            # which are linear forests and whose component sizes fit the blocks.
            feasible = []
            for subgraph in range(1 << len(edges)):
                adj = graph_adj(n, edges, subgraph)
                if is_linear_forest(adj) and fit_sizes(
                    [len(c) for c in components(adj)], [len(b) for b in layout]):
                    feasible.append(subgraph)
            for graph in range(1 << len(edges)):
                gl_opt = max(4*h.bit_count() + (l & graph).bit_count()
                             for h,l in patterns)
                perm_opt = 4*n + max((p & graph).bit_count() for p in perm_edges)
                assert gl_opt == perm_opt, (n, layout, graph, gl_opt, perm_opt)
                lf_opt = max(s.bit_count() for s in feasible if s & graph == s)
                assert perm_opt == 4*n + lf_opt
                graph_checks += 1
                forest_checks += 1
        counts.append((n,len(G),len(layouts)))
    return gl_checks, graph_checks, forest_checks, counts


def max_matching(adj):
    """Recursive vertex-selection optimum, not a permutation search."""
    def solve(unused):
        if not unused:
            return 0
        v = min(unused)
        remain = unused - {v}
        return max([solve(remain)] + [1 + solve(remain-{w}) for w in adj[v] & remain])
    return solve(set(range(len(adj))))


def block_transition():
    n = 6
    edges = pairs(n)
    layouts = [blocks(n,2), blocks(n,3)]
    masks = [{signed_masks(tuple(1 << p for p in perm), tangent_sets(layout), edges)[1]
              for perm in permutations(range(n))} for layout in layouts]
    partitions = [(set((0,)+tr),set(range(n)) - set((0,)+tr))
                  for tr in combinations(range(1,n),2)]
    checked = full = 0
    for graph in range(1<<len(edges)):
        adj = graph_adj(n,edges,graph)
        if any(len(a)>3 for a in adj):
            continue
        m = max((x & graph).bit_count() for x in masks[0])
        assert m == max_matching(adj)
        t = max((x & graph).bit_count() for x in masks[1])
        triple_edge_counts = [(sum(len(adj[v] & a) for v in a)//2,
                               sum(len(adj[v] & b) for v in b)//2)
                              for a,b in partitions]
        assert t == max(min(2,ca)+min(2,cb) for ca,cb in triple_edge_counts)
        p3_factor = any(ca>=2 and cb>=2 for ca,cb in triple_edge_counts)
        assert (t == 4) == p3_factor
        checked += 1
        full += p3_factor
    return checked, full


def random_basis(n,rng):
    span={0}
    cols=[]
    for _ in range(n):
        x = rng.choice([v for v in range(1,1<<n) if v not in span])
        cols.append(x)
        span |= {w ^ x for w in span}
    return tuple(cols)


def weighted_checks():
    rng = random.Random(93244)
    count = 0
    for n in (4,5,6,7):
        edges = pairs(n)
        for q in (1,2,3,n):
            layout = blocks(n,q)
            allowed = tangent_sets(layout)
            for _ in range(50):
                graph = rng.randrange(1 << len(edges))
                # Integral amplitudes; heavy square dominates weighted
                # incident light squares. Allow weight-zero terms.
                light_squares = [rng.randrange(5)**2 for _ in edges]
                incident = [0]*n
                for k,(i,j) in enumerate(edges):
                    if (graph>>k)&1:
                        incident[i]+=light_squares[k]
                        incident[j]+=light_squares[k]
                heavy_squares=[max(1,math.ceil(math.sqrt(s)))**2 for s in incident]
                cols = random_basis(n,rng)
                h,l = signed_masks(cols,allowed,edges)
                pcols = rounded_permutation(cols,layout,edges,h,l)
                h2,l2 = signed_masks(pcols,allowed,edges)
                before=weighted_reward(h,l,graph,heavy_squares,light_squares)
                after=weighted_reward(h2,l2,graph,heavy_squares,light_squares)
                assert before <= after
                count += 1
    return count


def bipartite_approximation():
    n=6
    edges=[(i,j) for i in range(3) for j in range(3,6)]
    count=0
    worst=1.0
    for graph in range(1 << len(edges)):
        subgraphs=list(submasks(graph))
        b_matching=max((s for s in subgraphs if all(len(a)<=2 for a in graph_adj(n,edges,s))),
                       key=int.bit_count)
        forest_opt=max(s.bit_count() for s in subgraphs
                       if is_linear_forest(graph_adj(n,edges,s)))
        adj=graph_adj(n,edges,b_matching)
        rounded=b_matching
        for comp in components(adj):
            if comp and all(len(adj[v])==2 for v in comp):
                assert len(comp)>=4
                k=next(k for k,(i,j) in enumerate(edges)
                       if i in comp and j in comp and b_matching>>k&1)
                rounded &= ~(1<<k)
        assert is_linear_forest(graph_adj(n,edges,rounded))
        assert 4*rounded.bit_count()>=3*forest_opt
        assert 20*(4*n+rounded.bit_count())>=19*(4*n+forest_opt)
        worst = min(worst, (4*n+rounded.bit_count())/(4*n+forest_opt))
        count += 1
    return count,worst


def apply_permutation(x,cols):
    out = 0
    for i,v in enumerate(cols):
        if x>>i&1:
            out ^= v
    return out


def phase_vector(n,rng):
    """S powers and CZ gates in the input computational basis."""
    s = [rng.randrange(4) for _ in range(n)]
    cz = [e for e in pairs(n) if rng.randrange(2)]
    return [1j**sum(s[i] for i in range(n) if x>>i&1)
            *(-1)**sum(1 for i,j in cz if x>>i&1 and x>>j&1)
            for x in range(1<<n)]


def energy(theta, signature, map_x, phases, terms):
    # R_Q(theta)|0> is cos(theta/2)|0>+sin(theta/2)|signature>
    # for Q=Y_i or Y_i X_j. Build the original-basis state C^dagger
    # R_Q(theta)|0> and evaluate the X-string energy independently.
    amp=[0j]*len(map_x)
    for x,target in enumerate(map_x):
        if target==0:
            amp[x]=math.cos(theta/2)*phases[x].conjugate()
        elif target==signature:
            amp[x]=math.sin(theta/2)*phases[x].conjugate()
    v=sum(coeff*sum(amp[x^mask].conjugate()*amp[x]
                    for x in range(len(map_x))) for mask,coeff in terms)
    assert abs(v.imag)<1e-12
    return v.real


def phase_gradient_checks():
    rng=random.Random(203563)
    count=0
    max_difference=0.0
    max_reward_error=0.0
    attenuated=0
    for n in (2,3,4,5,6):
        edges=pairs(n)
        for trial in range(40):
            graph=rng.randrange(1<<len(edges))
            # Restrict to subcubic examples for K=2 cap.
            while any(len(a)>3 for a in graph_adj(n,edges,graph)):
                graph=rng.randrange(1<<len(edges))
            cols=random_basis(n,rng)
            layout=blocks(n,rng.choice((1,2,3,n)))
            allowed=tangent_sets(layout)
            phases=phase_vector(n,rng)
            map_x=[apply_permutation(x,cols) for x in range(1<<n)]
            assert len(set(map_x)) == 1<<n and phases[0]==1
            terms=[(1<<i,-2) for i in range(n)] + [
                ((1<<i)^(1<<j),-1) for k,(i,j) in enumerate(edges) if graph>>k&1]
            # Compute exact column of C H C^dagger by separately mapping
            # the individual X strings; distinct signatures preclude collisions.
            target_coeffs={map_x[x]:c*phases[x] for x,c in terms}
            h,l=signed_masks(cols,allowed,edges)
            score=4*h.bit_count()+(l&graph).bit_count()
            phase_score=0.
            real_score=0.
            sign_score=0.
            for sig in allowed:
                eps=1e-6
                derivative=(energy(eps,sig,map_x,phases,terms)
                            -energy(-eps,sig,map_x,phases,terms))/(2*eps)
                exact=target_coeffs.get(sig,0j).real
                err=abs(derivative-exact)
                assert err<1e-8, (n,sig,derivative,exact)
                max_difference=max(max_difference,err)
                phase_score+=derivative**2
                all_one=[1+0j]*len(map_x)
                gr=(energy(eps,sig,map_x,all_one,terms)-energy(-eps,sig,map_x,all_one,terms))/(2*eps)
                flipped=[(x,-c) for x,c in terms]
                gs=(energy(eps,sig,map_x,all_one,flipped)-energy(-eps,sig,map_x,all_one,flipped))/(2*eps)
                assert abs(gr+gs)<1e-8
                real_score+=gr**2
                sign_score+=gs**2
                count+=1
            assert phase_score<=score+1e-7
            assert abs(real_score-score)<1e-7
            assert abs(sign_score-score)<1e-7
            max_reward_error=max(max_reward_error,abs(real_score-score))
            attenuated+=phase_score<score-1e-7
    return count, max_difference, max_reward_error, attenuated



def fermion_apply(mask, operations):
    """Apply right-to-left operator sequence, starting with the rightmost."""
    sign = 1
    for create,orb in operations:
        occupied = (mask >> orb) & 1
        if occupied == create:
            return None
        sign *= (-1)**((mask & ((1 << orb)-1)).bit_count())
        mask ^= 1 << orb
    return mask,sign


def double_excitation(p,q,k):
    return ((0,p),(0,q),(1,q+k),(1,p+k))


def adjoint_ops(ops):
    return tuple((1-create,orb) for create,orb in reversed(ops))


def complex_det(rows):
    a = [list(r) for r in rows]
    out = 1+0j
    for k in range(len(a)):
        r = max(range(k,len(a)),key=lambda i:abs(a[i][k]))
        if abs(a[r][k]) < 1e-15:
            return 0j
        if r != k:
            a[r],a[k] = a[k],a[r]
            out = -out
        pivot = a[k][k]
        out *= pivot
        for i in range(k+1,len(a)):
            mult = a[i][k]/pivot
            for j in range(k+1,len(a)):
                a[i][j] -= mult*a[k][j]
    return out


def slater_columns(k,rng,scale):
    """Orthonormal columns by complex Gram-Schmidt.

    Vary the relative virtual amplitude, including near-reference Slaters.
    """
    cols = []
    for c in range(k):
        v = [(rng.gauss(0,1)+1j*rng.gauss(0,1))*
             (scale if j>=k else 1) for j in range(2*k)]
        for u in cols:
            overlap = sum(a.conjugate()*b for a,b in zip(u,v))
            v = [b-overlap*a for a,b in zip(u,v)]
        norm = math.sqrt(sum(abs(a)**2 for a in v))
        cols.append([a/norm for a in v])
    return cols


def fermionic_checks():
    rng = random.Random(37198)
    wick_count = signs_count = span_count = slaters = 0
    max_wick_error = 0.
    min_slack = float('inf')
    for n in (2,3,4):
        k=n+1
        ref=(1<<k)-1
        virt_mask=ref<<k
        # All edges at these sizes: maximum degree <= 3.
        pq=[(0,i,2) for i in range(1,k)]+[(i,j,1) for i,j in combinations(range(1,k),2)]
        v=[(1<<0)^(1<<k)^(1<<i)^(1<<(i+k)) for i in range(1,k)]
        terms=[]
        expected={}
        for p,q,amp in pq:
            ops=double_excitation(p,q,k)
            f=fermion_apply(ref,ops)
            assert f is not None
            target,sign=f
            signature=v[q-1] if p==0 else v[p-1]^v[q-1]
            assert target^ref==signature
            assert fermion_apply(ref,adjoint_ops(ops)) is None
            # Absorb the occupation sign to realize a negative transition.
            coeff=-amp*sign
            assert coeff*sign==-amp and target not in expected
            expected[target]=-amp
            terms.append((p,q,coeff,ops))
            signs_count+=1
        words={ref^apply_permutation(x,v) for x in range(1<<n)}
        assert len(words)==1<<n and set(expected)<=words
        for word in words:
            assert word.bit_count()==k
            assert all(((word>>i)&1)+((word>>(i+k))&1)==1 for i in range(k))
            for p,q,coeff,ops in terms:
                for op in (ops,adjoint_ops(ops)):
                    outcome=fermion_apply(word,op)
                    assert outcome is None or outcome[0] in words
                    span_count+=1

        basis=[tuple(x) for x in combinations(range(2*k),k)]
        W=sum(abs(coeff) for _,_,coeff,_ in terms)
        gap=W+1
        for trial in range(30):
            scale=(.02,.2,1.,5.,20.)[trial%5]
            cols=slater_columns(k,rng,scale)
            # Statevector of Slater determinant in particle-number sector,
            # independent of the P-block formula in the analytical proof.
            state={sum(1<<i for i in occ):
                   complex_det([[cols[c][i] for c in range(k)] for i in occ])
                   for occ in basis}
            assert abs(sum(abs(a)**2 for a in state.values())-1)<1e-11
            P=[[sum(cols[c][i]*cols[c][j].conjugate() for c in range(k))
                for j in range(2*k)] for i in range(2*k)]
            x=sum(P[i][i].real for i in range(k,2*k))
            xv=sum(abs(a)**2*(word&virt_mask).bit_count() for word,a in state.items())
            assert abs(x-xv)<1e-11
            off_norm=sum(abs(P[i][j])**2 for i in range(k,2*k) for j in range(k))
            virtual_sq=sum(abs(P[i][j])**2 for i in range(k,2*k) for j in range(k,2*k))
            assert abs(off_norm-(x-virtual_sq))<1e-11 and off_norm<=x+1e-11
            E=gap*xv
            for p,q,coeff,ops in terms:
                expect=0j
                for word,a in state.items():
                    out=fermion_apply(word,ops)
                    if out is not None:
                        expect+=state[out[0]].conjugate()*out[1]*a
                wick=P[p][p+k]*P[q][q+k]-P[q][p+k]*P[p][q+k]
                err=abs(expect-wick)
                max_wick_error=max(max_wick_error,err)
                assert err<1e-11
                assert abs(expect)<=x/2+1e-11
                E+=2*coeff*expect.real
                wick_count+=1
            slack=E-(gap-W)*x
            min_slack=min(min_slack,slack)
            assert slack>=-1e-10 and E>-1e-10
            slaters+=1
    return signs_count,span_count,slaters,wick_count,max_wick_error,min_slack


def main():
    g,graph,f,c=finite_alignment()
    print("GL counts and distinct layouts (n, |GL(n,2)|, layouts):",c)
    print("Individual GL/layout structural rounding checks:", g)
    print("Exhaustive GL vs permutation graph/layout optima:", graph)
    print("Independent linear-forest plus component-packing comparisons:", f)
    n,p=block_transition()
    print("Subcubic six-vertex graphs, two/three-site blocks:",n)
    print("Six-vertex graphs with a P3 factor:",p)
    print("Random weighted rounding checks:",weighted_checks())
    b,r=bipartite_approximation()
    print("Bipartite 3+3 instances and worst observed reward ratio:",b,format(r,'.9f'))
    p,err,rew,atten=phase_gradient_checks()
    print("Numerical phase/sign gradient comparisons:",p)
    print("Largest absolute gradient discrepancy:",format(err,'.3g'))
    print("Largest phase-free reward discrepancy:",format(rew,'.3g'))
    print("Random phase-attenuated instances:",atten)
    signs,span,slaters,wick,werr,slack=fermionic_checks()
    print("Fermionic excitation-sign checks:",signs)
    print("Fermionic span/number-preservation operator actions:",span)
    print("Direct Slater sector-state computations:",slaters)
    print("Direct excitation expectation vs Wick identities:",wick)
    print("Largest Wick identity discrepancy:",format(werr,'.3g'))
    print("Minimum observed Slater energy-bound slack:",format(slack,'.3g'))
    print("PASS (finite enumeration and numerical identities only).")


if __name__=="__main__":
    main()
