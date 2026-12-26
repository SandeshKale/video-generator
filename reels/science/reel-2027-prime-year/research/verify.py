"""Every number the 2027 reel states, recomputed. Run: python3 research/verify.py"""
import math, datetime
def isp(k): return k > 1 and all(k % d for d in range(2, math.isqrt(k) + 1))
N = 2027
r = math.isqrt(N)
P = [p for p in range(2, r + 1) if isp(p)]
print('2027 prime:', isp(N), '| isqrt', r, '| 45^2 =', 45**2, '| 46^2 =', 46**2)
print('primes <= 45:', len(P), P)
print('remainders:', {p: N % p for p in P}, '| any divisible:', any(N % p == 0 for p in P))
print('2027 = 45^2 + 2:', N == 45**2 + 2, '| 2025 = 45*45:', 2025 == 45*45)
print('prime years 2000-2045:', [y for y in range(2000, 2046) if isp(y)])
print('previous prime year before 2027:', max(y for y in range(2, 2027) if isp(y)), '| next after 2027:', min(y for y in range(2028, 2200) if isp(y)), '| after 2029:', min(y for y in range(2030, 2200) if isp(y)))
print('2023 =', [d for d in range(2, 50) if 2023 % d == 0][:2], '(composite: 7 x 17 x 17)')
print('2026 = 2 x', 2026 // 2, '(1013 prime:', isp(1013), ')')
print('2027 leap:', N % 4 == 0 and (N % 100 != 0 or N % 400 == 0), '| days in 2027:', (datetime.date(2028,1,1) - datetime.date(2027,1,1)).days)
print('1 Jan 2027:', datetime.date(2027,1,1).strftime('%A'), '| 31 Dec 2027:', datetime.date(2027,12,31).strftime('%A'))
print('365 = 5 x 73:', 365 == 5 * 73, '| 73 prime:', isp(73))
print('twin primes 2027, 2029:', isp(2027) and isp(2029) and 2029 - 2027 == 2)
