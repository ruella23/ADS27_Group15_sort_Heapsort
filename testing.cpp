#include <iostream>
#include <string>
#include <algorithm>
#include <cstdlib>
#include <climits>

#include "heapsort.hpp"


namespace {

    // array generation
    void random_array(SortBuffer& buf){
    for(int* i = buf.begin(); i != buf.end(); ++i){
        *i = std::rand();
    }
    }

    void uniform_array(SortBuffer& buf){
        int j=std::rand();
        for(int* i=buf.begin();i != buf.end();++i){
            *i = j;
        }
    }

    void ordered_array(SortBuffer& buf){
            if (buf.begin() == buf.end()) return;
            *buf.begin()=0;
            for(int* i=buf.begin()+1;i != buf.end();++i){
            *i = *(i-1)+std::rand()%1000;
        }
    }

    void descending_array(SortBuffer& buf){
            if (buf.begin() == buf.end()) return;
            *buf.begin()=0;
            for(int* i=buf.begin()+1;i != buf.end();++i){
            *i = *(i-1)-std::rand()%1000;
        }
    }

    void duplicated_array(SortBuffer& buf){
            for(int* i = buf.begin(); i != buf.end(); ++i){
        *i = std::rand()%10;
    }
    }

 
void extreme_values_array(SortBuffer& buf) {
    const std::size_t n = buf.size();

    if (n == 0) return;

    buf.begin()[0] = INT_MIN;

    if (n == 1) return;

    buf.begin()[1] = INT_MAX;

    for (std::size_t i = 2; i < n; ++i) {
        buf.begin()[i] = static_cast<int>(i) - 2;
    }
}


    



    // reports
    int passed=0;
    int failed=0;

    void report(bool use_floyd, const std::string& test_name, bool passed_check){
        const std::string algorithm = use_floyd ? "Floyd" : "Williams";
        std::cout<<algorithm<<" - "<<test_name<<": "
                <<(passed_check ? "PASS" : "FAIL")<<'\n';

        if(passed_check){
            ++passed;
        } else {
            ++failed;
        }
    }

    void final_report(){
        std::cout<<"\nPassed checks: "<<passed<<"\nFailed checks: "<<failed;
    }

    void run_sort_test(int n, void (*fun)(SortBuffer&), bool use_floyd, std::string check_name){

        heritage::SortMetrics metrics;
        SortBuffer buf(n);
        SortBuffer buf_copy(n);

        fun(buf);
        std::copy(buf.begin(),buf.end(),buf_copy.begin());

        if(use_floyd){
            heritage::sort(buf, metrics);
        } else {
            heritage::sort_williams(buf, metrics);
        }
    
        std::sort(buf_copy.begin(),buf_copy.end());

        report(use_floyd, check_name, std::equal(buf.begin(),buf.end(),buf_copy.begin()));

    }
    void run_heap_test(int n, void (*fun)(SortBuffer&), bool use_floyd, std::string check_name){

        heritage::SortMetrics metrics;
        SortBuffer buf(n);

        fun(buf);

        if(use_floyd){
            build_floyd(buf.begin(), n, metrics);
        } else {
            build_williams(buf.begin(), n, metrics);
        }
    

        report(use_floyd, check_name, heritage::is_max_heap(buf.begin(),n));

    }


    void run_permutation_tests(bool use_floyd){

        for (int n = 1; n <= 8; ++n){
            SortBuffer permutation(n);
            SortBuffer buf(n);

            int expected[8];
            for (int i = 0; i < n; ++i) {
                permutation.begin()[i] = i;
                expected[i] = i;
            }

            bool all_passed = true;
            int permutations_tested = 0;

            int first_failed[8];
            bool found_failure = false;

            do {
                // Copy the current permutation before sorting it.
                std::copy(permutation.begin(),
                        permutation.end(),
                        buf.begin());

                heritage::SortMetrics metrics;

                // Run the selected sorting algorithm.
                if (use_floyd) {
                    heritage::sort(buf, metrics);
                } else {
                    heritage::sort_williams(buf, metrics);
                }

                ++permutations_tested;

                // All permutations of 0, 1, ..., n-1
                // must produce exactly this sorted sequence.
                bool correct = std::equal(
                    buf.begin(), buf.end(), expected
                );

                if (!correct) {
                    all_passed = false;

                    // Save only the first failing input for diagnosis.
                    if (!found_failure) {
                        std::copy(permutation.begin(),
                                permutation.end(),
                                first_failed);
                        found_failure = true;
                    }
                }

            } while (std::next_permutation(
                permutation.begin(), permutation.end()
            ));

            std::string name =
                "All permutations n=" + std::to_string(n) +
                " (" + std::to_string(permutations_tested) +
                " tested)";

            report(use_floyd, name, all_passed);

            if (found_failure) {
                std::cout << "    First failing input: ";
                for (int i = 0; i < n; ++i) {
                    std::cout << first_failed[i] << ' ';
                }
                std::cout << '\n';
            }
        }
    }


    void run_tests(bool use_floyd){

        int sizes[]= {1, 2, 3, 7, 8, 9, 15, 16, 17, 100, 1000, 10000};
        int seeds[]={12345,67890};

        for(int seed : seeds){
            std::srand(seed);
            std::cout<<"\nsrand() seed "<<std::to_string(seed)<<"\n";

            for(int n : sizes)   run_heap_test(n, random_array, use_floyd, "Random array of length "+std::to_string(n)+" - Is max heap");
            run_heap_test(0, random_array, use_floyd,"Empty array - Is max heap");
            run_heap_test(100, uniform_array, use_floyd,"Uniform array - Is max heap");
            run_heap_test(100, ordered_array, use_floyd,"Sorted array - Is max heap");
            run_heap_test(100, descending_array, use_floyd,"Descending array - Is max heap");
            run_heap_test(100, duplicated_array, use_floyd,"Array with duplicates - Is max heap");
            run_heap_test(100, extreme_values_array, use_floyd,"Array with MAX_INT and MIN_INT - Is max heap"); 

            for(int n : sizes)   run_sort_test(n, random_array, use_floyd, "Random array of length "+std::to_string(n)+" - Is sorted");
            run_sort_test(0, random_array, use_floyd,"Empty array - Is sorted");
            run_sort_test(100, uniform_array, use_floyd,"Uniform array - Is sorted");
            run_sort_test(100, ordered_array, use_floyd,"Sorted array - Is sorted");
            run_sort_test(100, descending_array, use_floyd,"Descending array - Is sorted");
            run_sort_test(100, duplicated_array, use_floyd,"Array with duplicates - Is sorted");
            run_sort_test(100, extreme_values_array, use_floyd,"Array with MAX_INT and MIN_INT - Is sorted"); 

        }

        run_permutation_tests(use_floyd);

    }

}

    int main(){
        
        run_tests(true);
        run_tests(false);
        final_report();

    return failed;

    }
