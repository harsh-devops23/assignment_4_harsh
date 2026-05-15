def mex(s):
    i = 0
    while i in s:
        i += 1
    return i


def compute_grundy(limit):
    grundy = [0] * (limit + 1)
    for n in range(2, limit + 1):
        seen = set()
        for k in range(n-1):
            left = k
            right = n - k - 2
            seen.add(grundy[left] ^ grundy[right])
        grundy[n] = mex(seen)
    return grundy


def main():
    print("=== Project Euler Problem 306 ===")
    print("Counting first player wins for n=1 to 100000\n")
    
    LIMIT = 100000
    grundy = compute_grundy(300)
    
    # Find losing remainders after pattern starts
    losing_mod = set()
    for n in range(52, 300):
        if grundy[n] == 0:
            losing_mod.add(n % 34)
    
    count = 0
    for n in range(1, LIMIT+1):
        if n < 52:
            if grundy[n] != 0:
                count += 1
        else:
            if n % 34 not in losing_mod:
                count += 1
    
    print(f"First player wins = {count}")
    print(f"Final Answer: {count}")


if __name__ == "__main__":
    main()