
# Cournot Equilibrium

## 1. Cournot Competition Before Licensing

Before licensing, the two firms have different marginal costs:

$$
c_1 < c_2
$$

The inverse demand function is:

$$
P = a-q_1-q_2
$$

The profit functions are:

$$
\pi_1=(a-q_1-q_2-c_1)q_1
$$

$$
\pi_2=(a-q_1-q_2-c_2)q_2
$$

### 1.1 Best Response Functions

Each firm maximizes its own profit, taking the rival's output as given.

For Firm 1, the first-order condition is:

$$
\frac{\partial \pi_1}{\partial q_1}
=a-2q_1-q_2-c_1=0
$$

Therefore, Firm 1's best response function is:

$$
BR_1(q_2)=\frac{a-c_1-q_2}{2}
$$

Similarly, for Firm 2:

$$
\frac{\partial \pi_2}{\partial q_2}
=a-q_1-2q_2-c_2=0
$$

Its best response function is:

$$
BR_2(q_1)=\frac{a-c_2-q_1}{2}
$$

### 1.2 Cournot Equilibrium

The Cournot equilibrium is determined by the intersection of the two best response functions.

Solving the system:

$$
\begin{cases}
2q_1+q_2=a-c_1\\
q_1+2q_2=a-c_2
\end{cases}
$$

We obtain:

$$
\boxed{q_1^0=\frac{a-2c_1+c_2}{3}}
$$

$$
\boxed{q_2^0=\frac{a-2c_2+c_1}{3}}
$$

The superscript 0 denotes the pre-licensing equilibrium.

Total market output is:

$$
\boxed{Q^0=\frac{2a-c_1-c_2}{3}}
$$

The equilibrium market price is:

$$
\boxed{P^0=\frac{a+c_1+c_2}{3}}
$$

We assume an interior equilibrium in which both firms produce positive quantities.

In particular:

$$
a+c_1>2c_2
$$

---

## 2. Cournot Competition After Licensing

After licensing, both firms obtain access to Firm 1's more efficient technology.

Their marginal costs become identical:

$$
c_1'=c_2'=c_1
$$

The post-licensing profit functions are:

$$
\pi_1^L=(a-q_1-q_2-c_1)q_1+F
$$

$$
\pi_2^L=(a-q_1-q_2-c_1)q_2-F
$$

Since the licensing fee F is fixed, it does not affect the firms' marginal output decisions.

### 2.1 Best Response Functions

For Firm 1:

$$
\frac{\partial\pi_1^L}{\partial q_1}
=a-2q_1-q_2-c_1=0
$$

Therefore:

$$
BR_1^L(q_2)=\frac{a-c_1-q_2}{2}
$$

For Firm 2:

$$
\frac{\partial\pi_2^L}{\partial q_2}
=a-q_1-2q_2-c_1=0
$$

Therefore:

$$
BR_2^L(q_1)=\frac{a-c_1-q_1}{2}
$$

### 2.2 Symmetric Cournot Equilibrium

Since both firms have identical marginal costs and face the same market demand, their best response functions are symmetric.

The equilibrium is determined by:

$$
\begin{cases}
2q_1+q_2=a-c_1\\
q_1+2q_2=a-c_1
\end{cases}
$$

Subtracting the two equations gives:

$$
q_1=q_2
$$

Substituting this condition into either equation:

$$
3q_1=a-c_1
$$

Therefore, the post-licensing equilibrium quantities are:

$$
\boxed{
q_1^L=q_2^L=\frac{a-c_1}{3}
}
$$

Total market output:

$$
\boxed{
Q^L=\frac{2(a-c_1)}{3}
}
$$

Equilibrium market price:

$$
\boxed{
P^L=\frac{a+2c_1}{3}
}
$$

We assume that a > c1.

---

## 3. Comparison Before and After Licensing

The changes in equilibrium outcomes are:

### Total Output

$$
Q^L-Q^0=\frac{c_2-c_1}{3}>0
$$

### Market Price

$$
P^L-P^0=-\frac{c_2-c_1}{3}<0
$$

### Firm 1's Output

$$
q_1^L-q_1^0=-\frac{c_2-c_1}{3}<0
$$

### Firm 2's Output

$$
q_2^L-q_2^0=\frac{2(c_2-c_1)}{3}>0
$$

Technology licensing reduces Firm 1's output but increases Firm 2's output.

More importantly, total market output increases and the equilibrium price decreases.

## 4. Economic Interpretation

Technology licensing eliminates the initial cost asymmetry between the two firms.

Firm 2 becomes more efficient and expands its production.

Although Firm 1 reduces its output, the increase in Firm 2's output is larger.

Consequently:

- Total market output increases.
- Market price decreases.
- The two firms produce equal quantities after licensing.

These results provide the basis for the subsequent analysis of consumer surplus and social welfare.
