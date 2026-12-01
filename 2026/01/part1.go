package main

import (
	"fmt"
	"maps"
	"os"
	"slices"
	"sort"
	"strconv"
	"strings"
)

func main() {
	ss, _ := os.ReadFile(os.Args[1])

	var nums []int

	for _, s := range strings.Split(strings.TrimSpace(string(ss)), "\n") {
		n, _ := strconv.Atoi(s)
		nums = append(nums, n)
	}

	freqs := make(map[int]int)

	for _, n := range nums {
		freqs[n]++
	}

	keys := slices.Collect(maps.Keys(freqs))

	sort.Slice(keys, func(i, j int) bool {
		a := keys[i]
		b := keys[j]
		return freqs[a] >= freqs[b]
	})

	for _, key := range keys {
		fmt.Println(key, "=>", freqs[key])
	}

	fmt.Println(keys[0] * keys[1] * keys[2])
}
