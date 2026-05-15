def digit_sum(n):
    return sum(int(d) for d in str(n))


def main():
    print("=== Project Euler Problem 56 ===")
    print("Finding maximum digit sum of a^b (a,b < 100)\n")
    
    max_sum = 0
    best_a = 0
    best_b = 0
    
    for a in range(1, 100):
        for b in range(1, 100):
            s = digit_sum(a ** b)
            if s > max_sum:
                max_sum = s
                best_a = a
                best_b = b
    
    print(f"Maximum digit sum = {max_sum}")
    print(f"Achieved by {best_a}^{best_b}")
    print(f"Final Answer: {max_sum}")


if __name__ == "__main__":
    main()