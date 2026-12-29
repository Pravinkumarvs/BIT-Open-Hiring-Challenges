def is_prime(n): return n > 1 and all(n % i for i in range(2, int(n**0.5)+1))
print("Primes:", [n for n in range(1, 50) if is_prime(n)])
print("Factorial 5:", eval("1*2*3*4*5"))
print("Reverse:", "codevita"[::-1])
