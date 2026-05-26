import random
import time
import matplotlib.pyplot as plt


def linear_search(arr, key):

    comparisons = 0

    for i in range(len(arr)):

        comparisons += 1

        if arr[i] == key:
            return i, comparisons

    return -1, comparisons



n = int(input("Enter the value of n: "))


elements = random.sample(range(1000, 9999), n)

begin_element = elements[0]
middle_element = elements[n // 2]
end_element = elements[-1]


cases = ["Beginning", "Middle", "End"]
execution_times = []

print("\n========== LINEAR SEARCH ANALYSIS ==========")



start = time.perf_counter()

position, comparisons = linear_search(elements, begin_element)

end = time.perf_counter()

best_time = (end - start) * 1000

execution_times.append(best_time)

print("\nBEST CASE → Beginning")
print("Position of Element :", position)
print("Number of Comparisons :", comparisons)
print("Execution Time :", "{:.6f}".format(best_time), "ms")




start = time.perf_counter()

position, comparisons = linear_search(elements, middle_element)

end = time.perf_counter()

average_time = (end - start) * 1000

execution_times.append(average_time)

print("\nAVERAGE CASE → Middle")
print("Position of Element :", position)
print("Number of Comparisons :", comparisons)
print("Execution Time :", "{:.6f}".format(average_time), "ms")




start = time.perf_counter()

position, comparisons = linear_search(elements, end_element)

end = time.perf_counter()

worst_time = (end - start) * 1000

execution_times.append(worst_time)

print("\nWORST CASE → End")
print("Position of Element :", position)
print("Number of Comparisons :", comparisons)
print("Execution Time :", "{:.6f}".format(worst_time), "ms")


plt.figure(figsize=(8, 5))

plt.plot(cases, execution_times, marker='o')

plt.title("Linear Search Performance")
plt.xlabel("Search Case")
plt.ylabel("Time Taken (ms)")

plt.grid(True)

plt.show()