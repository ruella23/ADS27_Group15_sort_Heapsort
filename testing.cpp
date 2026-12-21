#include <iostream>
#include <string>
#include <algorithm>

#include "heapsort.hpp"
// #include "srcSortBuffer.cpp"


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



    // reports
    int passed=0;
    int failed=0;

    void report(bool use_floyd, const std::string& test_name, bool passed_check){
        const std::string algorithm = use_floyd ? "Floyd" : "Williams";
        std::cout<<algorithm<<", "<<test_name<<": "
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

    // checks
    /*
    bool is_max_heap(){
        return false;
    }
*/

    void run_test(int n, void (*fun)(SortBuffer&), bool use_floyd, std::string check_name){

        heritage::SortMetrics metrics;
        SortBuffer buf(n);
        SortBuffer buf_copy(n);

        fun(buf);
        std::copy(buf.begin(),buf.end(),buf_copy.begin());

        if(use_floyd){
            sort(buf, metrics);
        } else {
            sort_williams(buf, metrics);
        }
    
        std::sort(buf_copy.begin(),buf_copy.end());

        report(use_floyd, check_name, std::equal(buf.begin(),buf.end(),buf_copy.begin()));

    }

    // IS MAX HEAP CHECKS WHEN? IN RUN TEST
    // WE BE PASSING FUNCS AS PARAMETERS NOW, SO NOT TO DECLARE THE SAME BUF 5K TIMES
    // FINISH RUN TEST HELPER TO MAKE A COPY OF ARRAYS AND CHECK THAT SORT AGAINST OURS
    // SHOULD I KEEP REPORT CALLER AND SORTER SEPARATED?
    // AFTERWARDS I SUGGEST FINDING OUT WHETHER STH COMPILES, OR WORKING IN THAT DIRECTION
    // 
    void run_tests(bool use_floyd){

        int sizes[]= {1, 2, 3, 7, 8, 9, 15, 16, 17, 10000};

        std::srand(12345);
        for(int n : sizes)   run_test(n, random_array, use_floyd, "Random array of length "+std::to_string(n));
        
        std::srand(67890);
        for(int n : sizes)   run_test(n, random_array, use_floyd, "Random array of length "+std::to_string(n));
        
        run_test(0, random_array, use_floyd,"Empty array");
        run_test(100, uniform_array, use_floyd,"Uniform array");
        run_test(100, ordered_array, use_floyd,"Sorted array");
        run_test(100, descending_array, use_floyd,"Descending array");
        run_test(100, duplicated_array, use_floyd,"Array with duplicates");

    }

}


    int main(){
        
        run_tests(true);
        run_tests(false);
        final_report();

    return 0;

    }