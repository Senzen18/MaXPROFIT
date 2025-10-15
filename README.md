# Solution for the Max Profit Problem

## 1) Objective of the Problem:
The objective of this problem is to determine the optimal combination of properties (Theatres, Pubs,
and Commercial Parks) to build within a specific time of n units to maximize total earnings. The key
constraints are:
- land is infinite,
- construction is sequential (only one building can be developed at a time).

## 2. Solution :
To solve this, we can use a greedy algorithm. The main idea is to always make the choice that seems
best at the current moment. In each step, we will decide which property to build next based on the
highest potential earnings for the remaining time.

## 3. The Algorithm :

### 1. Initialization:
- Start with the total time available, `n`.
- Initialize the count for Theatres (T), Pubs (P), and Commercial Parks (C) to zero.
- Initialize total earnings to zero.

### 2. Iterative Decision Making:
Repeat the following steps as long as there is enough time to build at least one property:

   a. **Calculate Potential Earnings:** For the current remaining time, calculate the potential total
   earnings for each type of property that can be built. The formula is:
      - Total Earnings = (Time Remaining - Construction Time) * Earning per Time Unit
   
   b. **Choose the best:** Compare the potential earnings of all properties that can be built within the
   time remaining. Select the property that yields the highest profit.
   
   c. **Update State:**
      - If a best option is found:
         - Add its calculated earnings to the total profit.
         - Subtract its construction time from the time remaining.
         - Increment the count of that property type (T, P, or C).
      - If no property can be built in the time remaining, exit the loop.

### 3. Final Output:
The value for current T,P<C are the number of properties that can be bult.