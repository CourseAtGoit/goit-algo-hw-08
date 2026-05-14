import heapq

def cable_cost(cables):
    # Create a min-heap from the list of cable costs
    heapq.heapify(cables)
    
    total_cost = 0
    
    # Continue until there is more than one cable left
    while len(cables) > 1:
        # Pop the two smallest cables
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Combine the two cables and calculate the cost
        combined_cost = first + second
        total_cost += combined_cost
        
        # Push the combined cable back into the heap
        heapq.heappush(cables, combined_cost)
    
    return total_cost

if __name__ == "__main__":
    cables = [4, 3, 2, 6]
    print("Minimum cost to connect all cables:", cable_cost(cables))