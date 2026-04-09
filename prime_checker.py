  import math
   
    def is_prime(n):
       """Checks if a number is prime."""
        if n <= 1:
             return False
         if n <= 3:
             return True
         if n % 2 == 0 or n % 3 == 0:
           return False
   
     # Check divisors from 5 up to sqrt(n), skipping even
      numbers
      for i in range(5, int(math.sqrt(n)) + 1, 6):
         if n % i == 0 or n % (i + 2) == 0:
               return False
   
     return True
   
    # Example usage:
   number = 29
    if is_prime(number):
        print(f"{number} is a prime number.")
    else:
       print(f"{number} is not a prime number.")