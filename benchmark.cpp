#include <iostream>
#include "SortBuffer.hpp"
#include "heapsort.hpp"

int main() {


SortBuffer floyd(10000);
SortBuffer williams(10000);

heritage::SortMetrics floyd_metrics;
heritage::SortMetrics williams_metrics;

heritage::sort(floyd, floyd_metrics);
heritage::sort_williams(williams, williams_metrics);

std::cout << "Floyd:\n";
floyd_metrics.print();

std::cout << "\nWilliams:\n";
williams_metrics.print();
}
