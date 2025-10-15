def find_max_profit(total_time):
 """
 Calculates the optimal mix of properties to maximize profit based on a greedy approach.
 Args:
 total_time (int): The total time units available for construction.
 Returns:
 A tuple containing the maximum earnings and a dictionary with the property counts.
 """
 # Dictionary for the properties {Name: (Construction Time, Earning per Unit)}
 properties = {
 'T': (5, 1500),
 'P': (4, 1000),
 'C': (10, 3000)
 }
 time_left = total_time
 properties_built = {'T': 0, 'P': 0, 'C': 0}
 total_earnings = 0
 while True:
        best_option = None
        highest_potential_profit = -1
        # Iterate through each property to find the best one to build
        for name, (build_time, earning_rate) in properties.items():
                if time_left >= build_time:
                # Calculate profit if we build this property now
                   current_profit = (time_left - build_time) * earning_rate

                # If this is the most profitable option so far, select it
                   if current_profit > highest_potential_profit:
                        highest_potential_profit = current_profit
                        best_option = name
                # If we found a property to build, update our state
        if best_option:
                build_time_for_choice = properties[best_option][0]

                total_earnings += highest_potential_profit
                time_left -= build_time_for_choice
                properties_built[best_option] += 1
                # If no property can be built in the remaining time, stop
        else:
                break
 return total_earnings, properties_built

#These are the test cases fro the question...
time_unit_1 = 7
earnings_1, solution_1 = find_max_profit(time_unit_1)
print(f"test case 1: time unit = {time_unit_1}")
print(f"Earnings: {int(earnings_1)}")
print(f"Solution: T: {solution_1['T']} P: {solution_1['P']} C: {solution_1['C']}\n")

# Test Case  2
time_unit_2 = 8
earnings_2, solution_2 = find_max_profit(time_unit_2)
print(f"test case 2: Time Unit = {time_unit_2}")
print(f"Earnings: {int(earnings_2)}")
print(f"Solution: T: {solution_2['T']} P: {solution_2['P']} C: {solution_2['C']}\n")


# Test Case  3 
time_unit_3 = 13
earnings_3, solution_3 = find_max_profit(time_unit_3)
print(f"test case 3: time tnit = {time_unit_3}")
print(f"Earnings: {int(earnings_3)}")
print(f"Solution: T: {solution_3['T']}   P: {solution_3['P']} C:    {solution_3['C']}\n")