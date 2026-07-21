import streamlit as st
import time
import random
import pandas as pd


# ----------------------------
# Interpolation Search
# ----------------------------
def interpolation_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons

        if arr[high] == arr[low]:
            break

        pos = low + int(
            ((target - arr[low]) * (high - low))
            / (arr[high] - arr[low])
        )

        if arr[pos] == target:
            return pos, comparisons
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons


# ----------------------------
# Binary Search
# ----------------------------
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


# ----------------------------
# Performance Analysis
# ----------------------------
def performance_analysis():
    sizes = [1000, 5000, 10000, 50000, 100000]

    data = []

    for size in sizes:

        arr = sorted(random.sample(range(size * 10), size))
        target = arr[random.randint(0, size - 1)]

        start = time.perf_counter()

        for _ in range(100):
            _, comp_is = interpolation_search(arr, target)

        is_time = (time.perf_counter() - start) / 100 * 1000

        start = time.perf_counter()

        for _ in range(100):
            _, comp_bs = binary_search(arr, target)

        bs_time = (time.perf_counter() - start) / 100 * 1000

        data.append([
            size,
            round(is_time, 6),
            round(bs_time, 6),
            comp_is,
            comp_bs
        ])

    df = pd.DataFrame(
        data,
        columns=[
            "Array Size",
            "Interpolation Time (ms)",
            "Binary Time (ms)",
            "Interpolation Comparisons",
            "Binary Comparisons"
        ]
    )

    return df


# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="Search Algorithm Analysis",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Interpolation Search vs Binary Search")

st.write(
    "Compare the performance of Interpolation Search and Binary Search."
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    arr_input = st.text_area(
        "Enter a Sorted Array (comma separated)",
        "2,5,10,15,23,35,48,60,75,90,105,120"
    )

with col2:
    target = st.number_input(
        "Enter Target Element",
        value=35,
        step=1
    )

if st.button("Search"):

    try:
        arr = list(map(int, arr_input.split(",")))

        idx_i, comp_i = interpolation_search(arr, target)
        idx_b, comp_b = binary_search(arr, target)

        st.subheader("Search Results")

        c1, c2 = st.columns(2)

        with c1:
            st.success("Interpolation Search")
            st.write(f"**Index:** {idx_i}")
            st.write(f"**Comparisons:** {comp_i}")

        with c2:
            st.info("Binary Search")
            st.write(f"**Index:** {idx_b}")
            st.write(f"**Comparisons:** {comp_b}")

    except:
        st.error("Please enter a valid comma-separated sorted array.")

st.markdown("---")

st.subheader("Performance Analysis")

if st.button("Run Performance Test"):

    df = performance_analysis()

    st.dataframe(df, use_container_width=True)

    st.subheader("Execution Time Comparison")

    chart = df.set_index("Array Size")[
        [
            "Interpolation Time (ms)",
            "Binary Time (ms)"
        ]
    ]

    st.line_chart(chart)

    st.subheader("Comparison Count")

    chart2 = df.set_index("Array Size")[
        [
            "Interpolation Comparisons",
            "Binary Comparisons"
        ]
    ]

    st.bar_chart(chart2)

st.markdown("---")
st.caption("DAA Lab Experiment • Interpolation Search vs Binary Search")
