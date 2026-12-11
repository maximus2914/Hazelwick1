bubItems = []
insItems = []

bubPass = 0
bubSwap = 0
bubComp = 0
insPass = 0
insSwap = 0
insComp = 0

def bubble_sort(items):
    n = len(items)
    swapped = True
    global bubPass
    global bubSwap
    global bubComp
    while swapped == True:
        swapped = False
        for i in range(0, (n - 2 - bubPass)):
            if items[i] > items[i+1]:
                temp = items[i]
                items[i] = items[i+1]
                items[i+1] = temp
                swapped = True
                bubSwap += 1
            bubComp += 1
        bubPass += 1
        print(f"Pass {bubPass}: {items}")
    print()
    print(f"Sorted List: {items}")

def insertion_sort(items): # <--------------------------------------------------------------------------------- THIS BROKEN -
    global insPass
    global insSwap
    global insComp
    for i in range(1, (len(items)-1)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j = j - 1
            insComp += 1
        insSwap += 1
        insPass += 1
        items[j + 1]
        print(f"Pass {insPass}: {items}")
    print()
    print(f"Sorted List: {items}")

num = int(input("Enter a value to add to the list, enter -1 to stop: "))

while num != -1:
    bubItems.insert(len(bubItems), num)
    insItems.insert(len(insItems), num)
    num = int(input("Enter a value to add to the list, enter -1 to stop: "))

print()
print(f"Your list is: {bubItems}")
print()
print("Bubble Sort:")
print()
bubble_sort(bubItems)
print()
print("Insertion Sort:")
print()
insertion_sort(insItems)
print()
print(f"Bubble Sort: {bubPass} Passes, {bubSwap} Swaps, {bubComp} Comparisons.")
print(f"Insertion Sort: {insPass} Passes, {insSwap} Swaps, {insComp} Comparisons.")