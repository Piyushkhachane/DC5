#!/usr/bin/env python
# coding: utf-8

# Practical no 5: -
# 
# Implement Ant colony optimization by solving the Traveling salesman problem using python
# Problem statement- A salesman needs to visit a set of cities exactly once and return to the original city. The task is to find the shortest possible route that the salesman can take to visit all the cities and return to the starting city.

# In[37]:


import numpy as np
import random


# In[258]:


# Distance matrix (example: 5 cities)
distances = np.array([
    [0, 2, 3, 10, 1],
    [2, 0, 6, 4, 3],
    [3, 6, 0, 8, 5],
    [10, 4, 8, 0, 6],
    [1, 3, 5, 6, 0]
])

num_cities = len(distances)
num_ants = 10
num_iterations = 3

alpha = 1       # importance of pheromone
beta = 2        # importance of distance
evaporation = 0.5
Q = 100         # pheromone deposit factor

# Initialize pheromone matrix
pheromone = np.ones((num_cities, num_cities))


# In[259]:


def calculate_probabilities(current_city, visited):
    probabilities = []

    for city in range(num_cities):
        if city not in visited:
            tau = pheromone[current_city][city] ** alpha
            eta = (1 / distances[current_city][city]) ** beta
            probabilities.append(tau * eta)
        else:
            probabilities.append(0)

    total = sum(probabilities)
    probabilities = [p / total if total > 0 else 0 for p in probabilities]

    return probabilities


def choose_next_city(probabilities):
    return np.random.choice(range(num_cities), p=probabilities)


def total_distance(tour):
    dist = 0
    for i in range(len(tour) - 1):
        dist += distances[tour[i]][tour[i+1]]
    dist += distances[tour[-1]][tour[0]]  # return to start
    return dist


# In[260]:


best_tour = None
best_length = float('inf')

for iteration in range(num_iterations):
    all_tours = []
    all_lengths = []
    iteration_best_length = float('inf')

    for ant in range(num_ants):
        start = random.randint(0, num_cities - 1)
        tour = [start]

        while len(tour) < num_cities:
            current_city = tour[-1]
            probs = calculate_probabilities(current_city, tour)
            next_city = choose_next_city(probs)
            tour.append(next_city)

        length = total_distance(tour)

        all_tours.append(tour)
        all_lengths.append(length)

        if length < iteration_best_length:
            iteration_best_length = length

        if length < best_length:
            best_length = length
            best_tour = tour

    # Evaporation
    pheromone *= (1 - evaporation)

    # Pheromone update
    for i in range(num_ants):
        tour = all_tours[i]
        length = all_lengths[i]

        for j in range(len(tour) - 1):
            pheromone[tour[j]][tour[j+1]] += Q / length
        pheromone[tour[-1]][tour[0]] += Q / length

    print(f"Iteration {iteration+1}:")
    for idx, dist in enumerate(all_lengths, start=1):
        print(f"  Ant {idx}: Distance = {dist}")
    print(f"Best So Far = {best_length}\n")

best_tour_route = []
for city in best_tour:
    best_tour_route.append(int(city))
best_tour_route.append(best_tour_route[0])

print("\nBest Tour:", " -> ".join(map(str, best_tour_route)))
print("Best Distance:", best_length)

