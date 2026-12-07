def sieve(n):
    is_prime=[True]*(n+1)
    is_prime[0]=False
    is_prime[1]=False
    crossing=0
    prime=2
    while prime * prime<=n:
        if is_prime[prime]:
            for multiple in range (prime * prime,n+1,prime):
                if is_prime[multiple]:
                    is_prime[multiple]=False
                    crossing+=1
        prime=prime+1
    primes=[]
    for k in range(2,n+1):
        if is_prime[k]:
            primes.append(k)
    return primes,crossing

number=int(input("enter a range to check: "))
primes,crossing=sieve(number)
print("Prime numbers:", len(primes))
print("Total primes found:", primes)
print("Total crossings:", crossing)