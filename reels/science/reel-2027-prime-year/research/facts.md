# Fact ledger — 2027 is a prime year (all tier A unless stated)

Method: every claim recomputed by `research/verify.py` (output in `verify-output.txt`), plus an outside check.

| # | Claim used in the reel | Evidence | Tier |
|---|---|---|---|
| F1 | 2027 is prime: no prime up to isqrt(2027)=45 divides it | trial division by the 14 primes 2,3,5,7,11,13,17,19,23,29,31,37,41,43; remainders 1,2,2,4,3,12,4,13,3,26,12,29,18,6 (none zero) | A (computed); PrimePages (t5k.org/curios, "2027") lists it as prime |
| F2 | Stopping at 45 is enough | 45×45 = 2025 < 2027 < 2116 = 46×46; a composite n has a factor ≤ √n | A (maths) |
| F3 | 2027 = 45² + 2 ("a perfect 45×45 square plus two spare cubes") | 2025 + 2 | A |
| F4 | 2025 was the square year 45×45 | 45×45 = 2025 | A |
| F5 | 2026 = 2×1013 (divides in two) | trial division | A |
| F6 | Previous prime year: 2017; next: 2029; then 2039 | prime years 2000-2045 = 2003, 2011, 2017, 2027, 2029, 2039 (see verify-output.txt); the reel only says 2017, 2029, 2039 | A (computed) |
| F7 | 2027 and 2029 are twin primes (differ by 2) | both prime, 2029−2027 = 2; PrimePages names 2029 as the greater twin of (2027, 2029) | A |
| F8 | 2027 is not a leap year, 365 days, 365 = 5×73 | Gregorian rule; 73 prime | A |
| F9 | 1 Jan 2027 is a Friday (and 31 Dec 2027 is a Friday) | Python datetime (proleptic Gregorian); calendar sites agree (inchcalculator.com, almanac.com list Friday, January 1, 2027) | A/B |

Correction caught while verifying: an AI search summary claimed 2023 was prime and that the previous prime year was 2023. That is false: 2023 = 7 × 17 × 17. Prime years before 2027 are 2017, 2011, 2003 (computed), so "2017" stands.

Honesty notes for the reel: "prime year" is a number-theory label, not luck or astrology. The reel states this itself (g11). "Twin primes" is the standard term for primes two apart.
Dating: published 1 Jan 2027 slot; every number is time-independent except "1 जनवरी, शुक्रवार" (true for that date).
