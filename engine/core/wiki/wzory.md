# Wybrane wzory matematyczne na egzamin maturalny z matematyki

> Centralna Komisja Egzaminacyjna

---

## Spis treści

1. [Wartość bezwzględna liczby](#1-wartość-bezwzględna-liczby)
2. [Potęgi i pierwiastki](#2-potęgi-i-pierwiastki)
3. [Logarytmy](#3-logarytmy)
4. [Silnia. Współczynnik dwumianowy](#4-silnia-współczynnik-dwumianowy)
5. [Wzór dwumianowy Newtona](#5-wzór-dwumianowy-newtona)
6. [Wzory skróconego mnożenia](#6-wzory-skróconego-mnożenia)
7. [Funkcja kwadratowa](#7-funkcja-kwadratowa)
8. [Ciągi](#8-ciągi)
9. [Trygonometria](#9-trygonometria)
10. [Planimetria](#10-planimetria)
11. [Geometria analityczna na płaszczyźnie kartezjańskiej](#11-geometria-analityczna-na-płaszczyźnie-kartezjańskiej)
12. [Stereometria](#12-stereometria)
13. [Kombinatoryka](#13-kombinatoryka)
14. [Rachunek prawdopodobieństwa](#14-rachunek-prawdopodobieństwa)
15. [Parametry danych statystycznych](#15-parametry-danych-statystycznych)
16. [Pochodna funkcji](#16-pochodna-funkcji)
---

## 1. Wartość bezwzględna liczby

Wartość bezwzględną liczby rzeczywistej $x$ definiujemy wzorem:

$$|x| = \begin{cases} x & \text{dla } x \geq 0 \\ -x & \text{dla } x < 0 \end{cases}$$

Liczba $|x|$ jest to odległość na osi liczbowej punktu o współrzędnej $x$ od punktu o współrzędnej $0$.

Dla dowolnej liczby $x$ mamy:

$$|x| \geq 0 \qquad |x| = 0 \iff x = 0 \qquad |-x| = |x|$$

Dla dowolnych liczb rzeczywistych $x, y$ mamy:

$$|x + y| \leq |x| + |y| \qquad |x - y| \leq |x| + |y| \qquad |x \cdot y| = |x| \cdot |y|$$

Ponadto, jeśli $y \neq 0$, to:

$$\left|\frac{x}{y}\right| = \frac{|x|}{|y|}$$

Dla dowolnych liczb rzeczywistych $a$ oraz $r \geq 0$ mamy:

$$|x - a| \leq r \iff a - r \leq x \leq a + r$$

$$|x - a| \geq r \iff x \leq a - r \text{ lub } x \geq a + r$$

---

## 2. Potęgi i pierwiastki

Niech $n$ będzie liczbą całkowitą dodatnią. Dla dowolnej liczby rzeczywistej $a$ definiujemy jej $n$-tą potęgę:

$$a^n = \underbrace{a \cdot a \cdot \ldots \cdot a}_{n \text{ razy}}$$

Pierwiastkiem arytmetycznym $\sqrt[n]{a}$ stopnia $n$ z liczby $a \geq 0$ nazywamy liczbę $b \geq 0$ taką, że $b^n = a$.

W szczególności, dla każdej liczby rzeczywistej $a$ prawdziwa jest równość:

$$\sqrt{a^2} = |a|$$

Jeżeli $a < 0$ oraz liczba $n$ jest nieparzysta, to $\sqrt[n]{a}$ oznacza liczbę $b < 0$ taką, że $b^n = a$.

W zbiorze liczb rzeczywistych pierwiastki stopni parzystych z liczb ujemnych nie istnieją.

Niech $m, n$ będą liczbami całkowitymi dodatnimi. Definiujemy:

- dla $a \neq 0$: $\quad a^{-n} = \dfrac{1}{a^n}$ oraz $a^0 = 1$
- dla $a \geq 0$: $\quad a^{\frac{m}{n}} = \sqrt[n]{a^m}$
- dla $a > 0$: $\quad a^{-\frac{m}{n}} = \dfrac{1}{\sqrt[n]{a^m}}$

Niech $r, s$ będą dowolnymi liczbami rzeczywistymi. Jeśli $a > 0$ i $b > 0$, to:

$$a^r \cdot a^s = a^{r+s} \qquad (a^r)^s = a^{r \cdot s} \qquad \frac{a^r}{a^s} = a^{r-s}$$

$$(a \cdot b)^r = a^r \cdot b^r \qquad \left(\frac{a}{b}\right)^r = \frac{a^r}{b^r}$$

Jeżeli wykładniki $r, s$ są liczbami całkowitymi, to powyższe wzory obowiązują dla wszystkich liczb $a \neq 0$ i $b \neq 0$.

Niech $x, y$ będą dowolnymi liczbami rzeczywistymi:

- Jeżeli $a \in (0, 1)$, to nierówność $a^x < a^y$ jest równoważna nierówności $x > y$.
- Jeżeli $a \in (1, +\infty)$, to nierówność $a^x < a^y$ jest równoważna nierówności $x < y$.

---

## 3. Logarytmy

Niech $a > 0$ i $a \neq 1$. Logarytmem $\log_a b$ liczby $b > 0$ przy podstawie $a$ nazywamy wykładnik $c$ potęgi, do której należy podnieść $a$, aby otrzymać $b$:

$$\log_a b = c \iff a^c = b$$

Równoważnie:

$$a^{\log_a b} = b$$

Dla dowolnych liczb rzeczywistych $x > 0$, $y > 0$ oraz $r$ prawdziwe są równości:

$$\log_a(x \cdot y) = \log_a x + \log_a y \qquad \log_a x^r = r \cdot \log_a x$$

$$\log_a\!\left(\frac{x}{y}\right) = \log_a x - \log_a y$$

**Wzór na zamianę podstawy logarytmu:** jeżeli $a > 0$, $a \neq 1$, $b > 0$, $b \neq 1$ oraz $c > 0$, to:

$$\log_b c = \frac{\log_a c}{\log_a b}$$

W szczególności:

$$\log_a b = \frac{1}{\log_b a}$$

Zapisy $\log x$ oraz $\lg x$ oznaczają $\log_{10} x$.

---

## 4. Silnia. Współczynnik dwumianowy

Silnią liczby całkowitej dodatniej $n$ nazywamy iloczyn kolejnych liczb całkowitych od $1$ do $n$ włącznie:

$$n! = 1 \cdot 2 \cdot \ldots \cdot n$$

Ponadto przyjmujemy umowę, że $0! = 1$.

Dla dowolnej liczby całkowitej $n \geq 0$ prawdziwa jest równość:

$$(n+1)! = n! \cdot (n+1)$$

Dla liczb całkowitych $n, k$ spełniających warunki $0 \leq k \leq n$ definiujemy **współczynnik dwumianowy** $\binom{n}{k}$ (symbol Newtona):

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

$$\binom{n}{k} = \frac{n(n-1)(n-2)\cdots(n-k+1)}{k!}$$

Prawdziwe są równości:

$$\binom{n}{0} = 1 \qquad \binom{n}{1} = n \qquad \binom{n}{n-1} = n \qquad \binom{n}{n} = 1$$

$$\binom{n}{k} = \binom{n}{n-k} \qquad \binom{n}{k} + \binom{n}{k+1} = \binom{n+1}{k+1}$$

---

## 5. Wzór dwumianowy Newtona

Dla dowolnej liczby całkowitej dodatniej $n$ oraz dla dowolnych liczb rzeczywistych $a, b$ mamy:

$$(a+b)^n = \binom{n}{0}a^n + \binom{n}{1}a^{n-1}b + \ldots + \binom{n}{k}a^{n-k}b^k + \ldots + \binom{n}{n-1}ab^{n-1} + \binom{n}{n}b^n$$

$$(a-b)^n = \binom{n}{0}a^n - \binom{n}{1}a^{n-1}b + \ldots + (-1)^k\binom{n}{k}a^{n-k}b^k + \ldots + (-1)^n\binom{n}{n}b^n$$

---

## 6. Wzory skróconego mnożenia

Dla dowolnych liczb rzeczywistych $a, b$:

$$(a+b)^2 = a^2 + 2ab + b^2$$

$$(a-b)^2 = a^2 - 2ab + b^2$$

$$(a+b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$

$$(a-b)^3 = a^3 - 3a^2b + 3ab^2 - b^3$$

Dla dowolnej liczby całkowitej dodatniej $n$ oraz dowolnych liczb rzeczywistych $a, b$ mamy:

$$a^n - b^n = (a-b)\!\left(a^{n-1} + a^{n-2}b + \ldots + a^{n-k}b^{k-1} + \ldots + ab^{n-2} + b^{n-1}\right)$$

W szczególności:

$$a^2 - b^2 = (a-b)(a+b) \qquad a^2 - 1 = (a-1)(a+1)$$

$$a^3 - b^3 = (a-b)(a^2+ab+b^2) \qquad a^3 - 1 = (a-1)(a^2+a+1)$$

$$a^3 + b^3 = (a+b)(a^2-ab+b^2) \qquad a^3 + 1 = (a+1)(a^2-a+1)$$

$$a^n - 1 = (a-1)(a^{n-1} + a^{n-2} + \ldots + a + 1)$$

---

## 7. Funkcja kwadratowa

**Wyróżnik** $\Delta$ trójmianu kwadratowego $ax^2 + bx + c$ ($a \neq 0$, $b, c \in \mathbb{R}$) zmiennej rzeczywistej $x$:

$$\boxed{\Delta = b^2 - 4ac}$$

**Postać ogólna** funkcji kwadratowej: $f(x) = ax^2 + bx + c$, $\;a \neq 0$, $\;b, c \in \mathbb{R}$, $\;x \in \mathbb{R}$.

Wykresem funkcji kwadratowej jest parabola o **wierzchołku** w punkcie:

$$\boxed{W = (p,\, q) \quad \text{gdzie} \quad p = -\frac{b}{2a}, \quad q = -\frac{\Delta}{4a}}$$

Gdy $a < 0$, to ramiona paraboli skierowane są ku dołowi. Gdy $a > 0$, to ramiona paraboli skierowane są ku górze.

### Liczba miejsc zerowych funkcji kwadratowej $f(x) = ax^2 + bx + c$

1. Jeżeli $\Delta > 0$, to funkcja kwadratowa ma **dwa miejsca zerowe**:

$$\boxed{x_1 = \frac{-b - \sqrt{\Delta}}{2a} \qquad x_2 = \frac{-b + \sqrt{\Delta}}{2a}}$$

2. Jeżeli $\Delta = 0$, to funkcja kwadratowa ma **dokładnie jedno miejsce zerowe**:

$$\boxed{x_1 = x_2 = -\frac{b}{2a}}$$

3. Jeżeli $\Delta < 0$, to funkcja kwadratowa **nie ma miejsc zerowych**.

**Postać kanoniczna** funkcji kwadratowej:

$$\boxed{f(x) = a(x - p)^2 + q}$$

**Postać iloczynowa** (gdy $\Delta \geq 0$):

$$\boxed{f(x) = a(x - x_1)(x - x_2)}$$

### Wzory Viète'a

Jeżeli $\Delta \geq 0$, to:

$$\boxed{x_1 + x_2 = -\frac{b}{a} \qquad x_1 \cdot x_2 = \frac{c}{a}}$$

---

## 8. Ciągi

### Ciąg arytmetyczny

Wzór na $n$-ty wyraz ciągu arytmetycznego $(a_n)$, określonego dla $n \geq 1$, o pierwszym wyrazie $a_1$ i różnicy $r$:

$$\boxed{a_n = a_1 + (n-1)r}$$

Wzory na sumę $S_n$ początkowych $n$ wyrazów:

$$\boxed{S_n = \frac{a_1 + a_n}{2} \cdot n \qquad S_n = \frac{2a_1 + (n-1)r}{2} \cdot n}$$

Dla sąsiednich wyrazów ciągu arytmetycznego ($n \geq 2$):

$$\boxed{a_n = \frac{a_{n-1} + a_{n+1}}{2}}$$

### Ciąg geometryczny

Wzór na $n$-ty wyraz ciągu geometrycznego $(a_n)$, określonego dla $n \geq 1$, o pierwszym wyrazie $a_1$ i ilorazie $q$:

$$\boxed{a_n = a_1 \cdot q^{n-1}} \quad \text{dla } n \geq 2$$

Wzory na sumę $S_n$ początkowych $n$ wyrazów:

$$\boxed{S_n = a_1 \cdot \frac{1-q^n}{1-q} \quad \text{dla } q \neq 1 \qquad S_n = n \cdot a_1 \quad \text{dla } q = 1}$$

Dla sąsiednich wyrazów ciągu geometrycznego ($n \geq 2$):

$$\boxed{a_n^2 = a_{n-1} \cdot a_{n+1}}$$

### Suma wyrazów nieskończonego ciągu geometrycznego

Jeżeli $|q| < 1$, to ciąg sum $(S_n)$ ma granicę:

$$\boxed{S = \lim_{n \to \infty} S_n = \frac{a_1}{1 - q}}$$

### Twierdzenie o granicy sumy, różnicy, iloczynu i ilorazu ciągów zbieżnych

Jeżeli $\lim_{n\to\infty} a_n = a$ oraz $\lim_{n\to\infty} b_n = b$, to:

$$\lim_{n\to\infty}(a_n + b_n) = a + b \qquad \lim_{n\to\infty}(a_n - b_n) = a - b \qquad \lim_{n\to\infty}(a_n \cdot b_n) = a \cdot b$$

Jeżeli ponadto $b_n \neq 0$ dla $n \geq 1$ oraz $b \neq 0$:

$$\lim_{n\to\infty}\frac{a_n}{b_n} = \frac{a}{b}$$

### Twierdzenie o trzech ciągach

Jeżeli $a_n \leq b_n \leq c_n$ dla $n \geq 1$ oraz $\lim_{n\to\infty} a_n = \lim_{n\to\infty} c_n = g$, to $\lim_{n\to\infty} b_n = g$.

### Procent składany

Kapitał końcowy $K_n$ po $n$ latach przy kapitale początkowym $K_0$ i oprocentowaniu $p\%$ w skali rocznej:

$$\boxed{K_n = K_0 \cdot \left(1 + \frac{p}{100}\right)^n}$$

### Wybrane granice

$$\lim_{n\to\infty}\left(1 + \frac{1}{n}\right)^n = e$$

$$\lim_{n\to\infty} \sqrt[n]{n} = 1$$

$$\lim_{n\to\infty} \sqrt[n]{a} = 1 \quad \text{dla każdego } a > 0$$

$$\lim_{n\to\infty} q^n = 0 \quad \text{dla każdego } q \in (-1,\, 1)$$

$$\lim_{n\to\infty} \frac{1}{n^k} = 0 \quad \text{dla każdego } k > 0$$

$$\lim_{n\to\infty} n^k = +\infty \quad \text{dla każdego } k > 0$$

---

## 9. Trygonometria

### Definicje funkcji trygonometrycznych kąta ostrego w trójkącie prostokątnym

$$\sin\alpha = \frac{a}{c} \qquad \cos\alpha = \frac{b}{c} \qquad \tg\alpha = \frac{a}{b}$$

gdzie $c$ – przeciwprostokątna, $a$ – przeciwległa do $\alpha$, $b$ – przyległa do $\alpha$.

### Definicje funkcji trygonometrycznych dowolnego kąta

Dla punktu $M(x, y)$ leżącego na okręgu o promieniu $r = |OM| = \sqrt{x^2 + y^2} > 0$:

$$\sin\alpha = \frac{y}{r} \qquad \cos\alpha = \frac{x}{r} \qquad \tg\alpha = \frac{y}{x} \quad (x \neq 0)$$

### Związki między funkcjami trygonometrycznymi tego samego kąta

$$\sin^2\alpha + \cos^2\alpha = 1$$

$$\tg\alpha = \frac{\sin\alpha}{\cos\alpha} \quad \text{dla } \alpha \neq \frac{\pi}{2} + k\pi,\ k \in \mathbb{Z}$$

### Wartości funkcji trygonometrycznych dla wybranych kątów

| $\alpha$ | $0°$ | $30°$ | $45°$ | $60°$ | $90°$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $\alpha$ [rad] | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ |
| $\sin\alpha$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ |
| $\cos\alpha$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\tg\alpha$ | $0$ | $\dfrac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | nie istnieje |

### Funkcje trygonometryczne sumy i różnicy kątów

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

$$\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$$

$$\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$$

$$\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$$

$$\tg(\alpha+\beta) = \frac{\tg\alpha + \tg\beta}{1 - \tg\alpha \cdot \tg\beta} \quad \text{gdy } \alpha,\beta,\alpha+\beta \neq \frac{\pi}{2} + k\pi,\ k\in\mathbb{Z}$$

$$\tg(\alpha-\beta) = \frac{\tg\alpha - \tg\beta}{1 + \tg\alpha \cdot \tg\beta} \quad \text{gdy } \alpha,\beta,\alpha-\beta \neq \frac{\pi}{2} + k\pi,\ k\in\mathbb{Z}$$

### Funkcje trygonometryczne podwojonego kąta

$$\sin 2\alpha = 2\sin\alpha\cos\alpha$$

$$\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = 2\cos^2\alpha - 1 = 1 - 2\sin^2\alpha$$

$$\tg 2\alpha = \frac{2\tg\alpha}{1 - \tg^2\alpha} \quad \text{(o ile } \tg\alpha \text{ istnieje i } \tg^2\alpha \neq 1\text{)}$$

### Wybrane wzory redukcyjne

$$\sin(90° - \alpha) = \cos\alpha \qquad \cos(90° - \alpha) = \sin\alpha$$

$$\sin(90° + \alpha) = \cos\alpha \qquad \cos(90° + \alpha) = -\sin\alpha$$

$$\sin(180° - \alpha) = \sin\alpha \qquad \cos(180° - \alpha) = -\cos\alpha \qquad \tg(180° - \alpha) = -\tg\alpha$$

$$\sin(180° + \alpha) = -\sin\alpha \qquad \cos(180° + \alpha) = -\cos\alpha \qquad \tg(180° + \alpha) = \tg\alpha$$

### Sumy, różnice i iloczyny funkcji trygonometrycznych

$$\sin\alpha + \sin\beta = 2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$$

$$\cos\alpha + \cos\beta = 2\cos\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$$

$$\sin\alpha - \sin\beta = 2\cos\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$$

$$\cos\alpha - \cos\beta = -2\sin\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}$$

$$\sin\alpha \cdot \sin\beta = -\frac{1}{2}\left[\cos(\alpha+\beta) - \cos(\alpha-\beta)\right]$$

$$\cos\alpha \cdot \cos\beta = \frac{1}{2}\left[\cos(\alpha+\beta) + \cos(\alpha-\beta)\right]$$

$$\sin\alpha \cdot \cos\beta = \frac{1}{2}\left[\sin(\alpha+\beta) + \sin(\alpha-\beta)\right]$$

### Okresowość funkcji trygonometrycznych

Dla każdego kąta $\alpha$ i liczby całkowitej $k$:

$$\sin(\alpha + k \cdot 360°) = \sin\alpha \qquad \cos(\alpha + k \cdot 360°) = \cos\alpha$$

$$\tg(\alpha + k \cdot 180°) = \tg\alpha$$

---

## 10. Planimetria

Przyjmujemy następujące oznaczenia w trójkącie $ABC$:

- $a, b, c$ – długości boków trójkąta $ABC$
- $\alpha, \beta, \gamma$ – miary kątów wewnętrznych przy wierzchołkach $A, B, C$
- $R, r$ – promienie okręgów odpowiednio opisanego i wpisanego w trójkąt $ABC$
- $h_a, h_b, h_c$ – wysokości trójkąta opuszczone odpowiednio z wierzchołków $A, B, C$
- $p$ – połowa obwodu trójkąta $ABC$:

$$\boxed{p = \frac{a+b+c}{2}}$$

### Twierdzenie Pitagorasa

Jeżeli w trójkącie $ABC$ kąt $\gamma$ jest kątem prostym, to:

$$\boxed{a^2 + b^2 = c^2}$$

Jeżeli $a^2 + b^2 = c^2$, to kąt $\gamma$ jest kątem prostym (twierdzenie odwrotne).

### Twierdzenie sinusów

$$\boxed{\frac{a}{\sin\alpha} = 2R \qquad \frac{b}{\sin\beta} = 2R \qquad \frac{c}{\sin\gamma} = 2R}$$

### Twierdzenie cosinusów

$$\boxed{a^2 = b^2 + c^2 - 2bc\cos\alpha}$$

$$b^2 = a^2 + c^2 - 2ac\cos\beta$$

$$c^2 = a^2 + b^2 - 2ab\cos\gamma$$

### Wzory na pole trójkąta $ABC$

$$P_{\triangle ABC} = \frac{1}{2}a \cdot h_a = \frac{1}{2}b \cdot h_b = \frac{1}{2}c \cdot h_c$$

$$P_{\triangle ABC} = \frac{1}{2}ab\sin\gamma = \frac{1}{2}bc\sin\alpha = \frac{1}{2}ca\sin\beta$$

$$P_{\triangle ABC} = \frac{abc}{4R} \qquad P_{\triangle ABC} = p \cdot r$$

$$P_{\triangle ABC} = \sqrt{p(p-a)(p-b)(p-c)}$$

$$P_{\triangle ABC} = \frac{1}{2}a^2 \cdot \frac{\sin\beta\sin\gamma}{\sin\alpha} = \frac{1}{2}b^2 \cdot \frac{\sin\gamma\sin\alpha}{\sin\beta} = \frac{1}{2}c^2 \cdot \frac{\sin\alpha\sin\beta}{\sin\gamma}$$

$$P_{\triangle ABC} = 2R^2 \sin\alpha\sin\beta\sin\gamma$$

### Związki miarowe w trójkącie prostokątnym

Jeżeli kąt przy wierzchołku $C$ jest kątem prostym, a $D$ – spodek wysokości z $C$ na $AB$:

$$h_c = \sqrt{|AD| \cdot |DB|} \qquad h_c = \frac{ab}{c}$$

$$r = \frac{a+b-c}{2} \qquad R = \frac{1}{2}c$$

$$a = c\sin\alpha = c\cos\beta = b\tg\alpha = \frac{b}{\tg\beta}$$

### Związki miarowe w trójkącie równobocznym

($a$ – bok, $h$ – wysokość)

$$h = \frac{a\sqrt{3}}{2} \qquad P_\triangle = \frac{a^2\sqrt{3}}{4}$$

$$r = \frac{1}{3}h \qquad R = \frac{2}{3}h$$

### Cechy przystawania trójkątów

a) **bok–bok–bok**: $|AB|=|KL|$, $|BC|=|KM|$, $|CA|=|ML|$

b) **bok–kąt–bok**: $|AB|=|KL|$, $|BC|=|KM|$ i $|\angle ABC|=|\angle LKM|$

c) **kąt–bok–kąt**: $|AB|=|KL|$ oraz $|\angle BAC|=|\angle KLM|$ i $|\angle ABC|=|\angle LKM|$

### Cechy podobieństwa trójkątów

a) **bok–bok–bok**: $\dfrac{|AB|}{|KL|}=\dfrac{|BC|}{|LM|}=\dfrac{|CA|}{|MK|}$

b) **bok–kąt–bok**: $\dfrac{|AB|}{|KL|}=\dfrac{|AC|}{|KM|}$ i $|\angle BAC|=|\angle LKM|$

c) **kąt–kąt–kąt**: $|\angle BAC|=|\angle LKM|$, $|\angle ABC|=|\angle KLM|$, $|\angle ACB|=|\angle KML|$

### Twierdzenie o dwusiecznej kąta

Jeżeli dwusieczna kąta wewnętrznego (zewnętrznego) trójkąta $ABC$ z wierzchołka $C$ przecina prostą $AB$ w punkcie $D$, to:

$$\frac{|AD|}{|BD|} = \frac{|AC|}{|BC|}$$

### Twierdzenie Talesa

Jeżeli $\dfrac{|AB|}{|PA|} = \dfrac{|CD|}{|PC|}$, to proste $AC$ i $BD$ są równoległe.
Jeżeli proste $AC$ i $BD$ są równoległe, to $\dfrac{|AB|}{|PA|} = \dfrac{|CD|}{|PC|}$.

### Koło

$$\boxed{P = \pi r^2 \qquad L = 2\pi r}$$

### Wycinek koła

Pole $P$ wycinka koła o promieniu $r$ i kącie środkowym $\alpha$ (w stopniach):

$$P = \frac{\alpha}{360°} \cdot \pi r^2$$

Długość łuku $AB$:

$$L = \frac{\alpha}{360°} \cdot 2\pi r$$

### Kąty w okręgu

- Miara kąta wpisanego jest równa połowie miary kąta środkowego opartego na tym samym łuku.
- Kąt wpisany oparty na półokręgu jest kątem prostym.
- Kąty wpisane oparte na tym samym łuku są równe.

### Twierdzenie o kącie między styczną i cięciwą

$$|\angle APB| = |\angle CAB| \qquad |\angle AOB| = 2 \cdot |\angle CAB|$$

### Twierdzenie o odcinkach stycznych

Jeżeli styczne do okręgu w punktach $A$ i $B$ przecinają się w punkcie $P$, to:

$$|PA| = |PB|$$

### Twierdzenie o odcinkach siecznej i stycznej

$$|PA| \cdot |PB| = |PC|^2$$

### Czworokąty

**Trapez** – czworokąt z co najmniej jedną parą boków równoległych. Pole:

$$P = \frac{a+b}{2} \cdot h$$

**Równoległobok** – czworokąt z dwiema parami boków równoległych. Pole:

$$P = ah \qquad P = a \cdot b \cdot \sin\alpha \qquad P = \frac{1}{2}|AC| \cdot |BD| \cdot \sin\gamma$$

**Romb** – czworokąt z wszystkimi bokami jednakowej długości. Pole:

$$P = ah \qquad P = a^2\sin\alpha \qquad P = \frac{1}{2}|AC| \cdot |BD|$$

**Deltoid** – czworokąt wypukły z osią symetrii zawierającą jedną z przekątnych. Pole:

$$P = \frac{1}{2}|AC| \cdot |BD|$$

### Okrąg opisany na czworokącie

Na czworokącie można opisać okrąg $\iff$ sumy miar przeciwległych kątów wewnętrznych są równe $180°$:

$$\alpha + \gamma = 180° \qquad \beta + \delta = 180°$$

### Okrąg wpisany w czworokąt

W czworokąt wypukły można wpisać okrąg $\iff$ sumy długości przeciwległych boków są równe:

$$a + c = b + d$$

### Pola figur podobnych

Jeżeli figura $\mathcal{B}$ o polu $P_{\mathcal{B}}$ jest podobna do figury $\mathcal{A}$ o polu $P_{\mathcal{A}}$ w skali $k$, to:

$$\frac{P_{\mathcal{B}}}{P_{\mathcal{A}}} = k^2$$

---

## 11. Geometria analityczna na płaszczyźnie kartezjańskiej

### Długość odcinka

Długość odcinka $AB$ o końcach $A = (x_A, y_A)$ oraz $B = (x_B, y_B)$:

$$\boxed{|AB| = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}}$$

### Współrzędne środka odcinka

Współrzędne środka $S = (x_S, y_S)$ odcinka $AB$:

$$\boxed{x_S = \frac{x_A + x_B}{2} \qquad y_S = \frac{y_A + y_B}{2}}$$

### Równanie kierunkowe prostej

$$\boxed{y = ax + b} \qquad a = \tg\alpha$$

Równanie prostej o współczynniku $a$, przechodzącej przez punkt $P = (x_0, y_0)$:

$$y = a(x - x_0) + y_0$$

Równanie prostej przez dwa punkty $A = (x_A, y_A)$, $B = (x_B, y_B)$:

$$y - y_A = a(x - x_A) \quad \text{gdzie} \quad a = \frac{y_B - y_A}{x_B - x_A} \quad (x_B \neq x_A)$$

### Równanie ogólne prostej

$$Ax + By + C = 0, \quad A, B, C \in \mathbb{R},\ A^2 + B^2 \neq 0$$

Równanie ogólne prostej przez dwa punkty $A$, $B$:

$$(y - y_A)(x_B - x_A) - (y_B - y_A)(x - x_A) = 0$$

### Proste równoległe

- równania kierunkowe: $a_1 = a_2$
- równania ogólne: $A_1 B_2 - A_2 B_1 = 0$

### Proste prostopadłe

- równania kierunkowe: $a_1 \cdot a_2 = -1$
- równania ogólne: $A_1 A_2 + B_1 B_2 = 0$

### Odległość punktu od prostej

Odległość $d$ punktu $P(x_0, y_0)$ od prostej $Ax + By + C = 0$:

$$\boxed{d = \frac{|A \cdot x_0 + B \cdot y_0 + C|}{\sqrt{A^2 + B^2}}}$$

### Równanie okręgu

Postać kanoniczna okręgu o środku $S = (a, b)$ i promieniu $r > 0$:

$$\boxed{(x-a)^2 + (y-b)^2 = r^2}$$

Postać ogólna:

$$x^2 + y^2 - 2ax - 2by + c = 0 \quad \text{gdzie } c = a^2 + b^2 - r^2$$

### Współrzędne wektora, długość wektora, działania na wektorach

Współrzędne wektora $\overrightarrow{AB}$ zaczepionego w punkcie $A = (x_A, y_A)$:

$$\overrightarrow{AB} = [x_B - x_A,\ y_B - y_A]$$

Dla $\vec{u} = [u_1, u_2]$ oraz $\vec{v} = [v_1, v_2]$, $a \in \mathbb{R}$:

$$\vec{u} + \vec{v} = [u_1 + v_1,\ u_2 + v_2] \qquad a \cdot \vec{u} = [a u_1,\ a u_2]$$

$$|\vec{u}| = \sqrt{u_1^2 + u_2^2}$$

### Przekształcenia geometryczne

- **Przesunięcie** o wektor $\vec{u} = [a, b]$: $\quad P(x,y) \mapsto P'(x+a,\ y+b)$
- **Symetria osiowa** względem osi $Ox$: $\quad P(x,y) \mapsto P'(x,\ -y)$
- **Symetria osiowa** względem osi $Oy$: $\quad P(x,y) \mapsto P'(-x,\ y)$
- **Symetria środkowa** względem punktu $K = (a,b)$: $\quad P(x,y) \mapsto P'(2a-x,\ 2b-y)$
- **Symetria środkowa** względem początku układu: $\quad P(x,y) \mapsto P'(-x,\ -y)$

### Pole trójkąta

Pole trójkąta $ABC$ o wierzchołkach $A=(x_A,y_A)$, $B=(x_B,y_B)$, $C=(x_C,y_C)$:

$$P_{\triangle ABC} = \frac{1}{2}\left|(x_B - x_A)(y_C - y_A) - (y_B - y_A)(x_C - x_A)\right|$$

### Współrzędne środka ciężkości trójkąta

$$x_S = \frac{x_A + x_B + x_C}{3} \qquad y_S = \frac{y_A + y_B + y_C}{3}$$

---

## 12. Stereometria

### Twierdzenie o trzech prostych prostopadłych

Prosta $k$ przebija płaszczyznę w punkcie $P$ pod kątem ostrym. Prosta $l$ jest rzutem prostokątnym $k$ na tę płaszczyznę. Prosta $m$ leży na tej płaszczyźnie i przechodzi przez $P$.

Prosta $m \perp k \iff m \perp l$.

Przyjmujemy oznaczenia:
- $P_c$ – pole powierzchni całkowitej
- $P_b$ – pole powierzchni bocznej
- $P_p$ – pole podstawy
- $V$ – objętość

### Prostopadłościan

($a, b, c$ – długości krawędzi)

$$P_c = 2(ab + bc + ca) \qquad V = abc$$

### Graniastosłup prosty

($Ob$ – obwód podstawy, $h$ – wysokość)

$$P_b = Ob \cdot h \qquad V = P_p \cdot h$$

### Ostrosłup

$$V = \frac{1}{3} P_p \cdot h$$

### Walec

($r$ – promień podstawy, $h$ – wysokość)

$$P_b = 2\pi r h \qquad P_c = 2\pi r(r + h) \qquad V = \pi r^2 h$$

### Stożek

($r$ – promień podstawy, $h$ – wysokość, $l$ – tworząca)

$$P_b = \pi r l \qquad P_c = \pi r(r + l) \qquad V = \frac{1}{3}\pi r^2 h$$

### Kula

$$\boxed{P_c = 4\pi r^2 \qquad V = \frac{4}{3}\pi r^3}$$

---

## 13. Kombinatoryka

**Permutacje** – liczba sposobów ustawienia $n$ różnych elementów w ciąg: $\quad n!$

**Kombinacje** – liczba sposobów wyboru $k$ elementów spośród $n$ różnych ($0 \leq k \leq n$): $\quad \dbinom{n}{k}$

**Wariacje z powtórzeniami** – liczba ciągów $k$-wyrazowych (niekoniecznie różnych) z $n$ elementów: $\quad n^k$

**Wariacje bez powtórzeń** – liczba ciągów $k$-wyrazowych różnych z $n$ elementów ($1 \leq k \leq n$):

$$\frac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$$

---

## 14. Rachunek prawdopodobieństwa

### Własności prawdopodobieństwa

$$0 \leq P(A) \leq 1 \quad \text{dla każdego zdarzenia } A \subset \Omega$$

$$P(\emptyset) = 0 \qquad P(\Omega) = 1$$

$$P(A) \leq P(B) \quad \text{dla } A \subset B \subset \Omega$$

$$P(A') = 1 - P(A)$$

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

$$P(A \cup B) \leq P(A) + P(B)$$

### Klasyczna definicja prawdopodobieństwa

$$\boxed{P(A) = \frac{|A|}{|\Omega|}}$$

### Schemat Bernoullego

Prawdopodobieństwo uzyskania dokładnie $k$ sukcesów w $n$ próbach ($p$ – prawdopodobieństwo sukcesu, $q = 1-p$):

$$\boxed{P_n(k) = \binom{n}{k} \cdot p^k \cdot q^{n-k}}$$

### Prawdopodobieństwo warunkowe

$$\boxed{P(A|B) = \frac{P(A \cap B)}{P(B)}} \quad (P(B) > 0)$$

### Twierdzenie o prawdopodobieństwie całkowitym

Jeżeli zdarzenia $B_1, B_2, \ldots, B_n$ są parami rozłączne, $B_1 \cup \ldots \cup B_n = \Omega$ i $P(B_i) > 0$, to:

$$P(A) = P(A|B_1)P(B_1) + P(A|B_2)P(B_2) + \ldots + P(A|B_n)P(B_n)$$

### Twierdzenie Bayesa

Przy warunkach jak powyżej oraz $P(A) > 0$:

$$P(B_k|A) = \frac{P(B_k) \cdot P(A|B_k)}{P(A|B_1)P(B_1) + P(A|B_2)P(B_2) + \ldots + P(A|B_n)P(B_n)}$$

### Wartość oczekiwana zmiennej losowej

$$\mathbb{E}(X) = x_1 p_1 + x_2 p_2 + \ldots + x_n p_n$$

---

## 15. Parametry danych statystycznych

### Średnia arytmetyczna

$$\bar{a} = \frac{a_1 + a_2 + \ldots + a_n}{n}$$

### Średnia geometryczna

$$\bar{g} = \sqrt[n]{a_1 \cdot a_2 \cdot \ldots \cdot a_n}$$

### Średnia kwadratowa

$$\bar{k} = \sqrt{\frac{a_1^2 + a_2^2 + \ldots + a_n^2}{n}}$$

### Nierówności między średnimi

Dla liczb nieujemnych $a_1, a_2, \ldots, a_n$:

$$\bar{k} \geq \bar{a} \geq \bar{g}$$

Równość zachodzi $\iff a_1 = a_2 = \ldots = a_n$.

### Średnia ważona

$$\bar{s} = \frac{w_1 a_1 + w_2 a_2 + \ldots + w_n a_n}{w_1 + w_2 + \ldots + w_n}$$

### Mediana

Mediana uporządkowanego zbioru $n$ danych $a_1 \leq a_2 \leq \ldots \leq a_n$:

- dla $n$ nieparzystych: $a_{\frac{n+1}{2}}$ (wyraz środkowy)
- dla $n$ parzystych: $\dfrac{1}{2}\!\left(a_{\frac{n}{2}} + a_{\frac{n}{2}+1}\right)$ (średnia dwóch środkowych wyrazów)

### Wariancja i odchylenie standardowe

$$\sigma^2 = \frac{(a_1-\bar{a})^2 + (a_2-\bar{a})^2 + \ldots + (a_n-\bar{a})^2}{n}$$

Równoważnie:

$$\sigma^2 = \frac{a_1^2 + a_2^2 + \ldots + a_n^2}{n} - \bar{a}^2$$

Odchylenie standardowe:

$$\sigma = \sqrt{\frac{(a_1-\bar{a})^2 + (a_2-\bar{a})^2 + \ldots + (a_n-\bar{a})^2}{n}}$$

---

## 16. Pochodna funkcji

### Reguły różniczkowania

$$[c \cdot f(x)]' = c \cdot f'(x) \quad (c \in \mathbb{R})$$

$$[f(x) + g(x)]' = f'(x) + g'(x)$$

$$[f(x) - g(x)]' = f'(x) - g'(x)$$

$$[f(x) \cdot g(x)]' = f'(x) \cdot g(x) + f(x) \cdot g'(x)$$

$$\left[\frac{f(x)}{g(x)}\right]' = \frac{f'(x) \cdot g(x) - f(x) \cdot g'(x)}{[g(x)]^2} \quad (g(x) \neq 0)$$

$$[g(f(x))]' = g'(f(x)) \cdot f'(x)$$

### Pochodne wybranych funkcji

| Funkcja $f(x)$ | Pochodna $f'(x)$ |
|:---:|:---:|
| $c$ | $0$ |
| $ax + b$ | $a$ |
| $ax^2 + bx + c$ | $2ax + b$ |
| $x^r$ | $r \cdot x^{r-1}$ |
| $\dfrac{a}{x}$ | $-\dfrac{a}{x^2}$ |
| $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ |
| $\sin x$ | $\cos x$ |
| $\cos x$ | $-\sin x$ |
| $\tg x$ | $\dfrac{1}{\cos^2 x}$ |
| $e^x$ | $e^x$ |

(gdzie $e \approx 2{,}72$ – liczba Eulera)

### Równanie stycznej

Równanie stycznej do wykresu funkcji $f$ w punkcie $(x_0, f(x_0))$:

$$\boxed{y = a(x - x_0) + f(x_0) \quad \text{gdzie} \quad a = f'(x_0)}$$

---