import multiprocessing
from mpire import WorkerPool
from pprint import pprint

def get_list_of_divisors(number):
    n = int(pow(number,0.5))
    rv = []
    for i in range(1,n+1):
        if number%i==0:
            rv.append(i)
            rv.append(number//i)
    rv = sorted(list(set(rv)))
    l = len(rv)
    return {
        "list_of_divisors":rv,
        "number_of_divisors":l,
        "number":number
    }
    
def get_list_of_divisors_for_range(start,end):
    results = []
    for i in range(start,end):
        my_dict = {"number":i}
        results.append(my_dict)
    num_cores = max(multiprocessing.cpu_count()//2,1)
    with WorkerPool(n_jobs=num_cores,daemon=False) as pool:
        results = pool.map(get_list_of_divisors,results,progress_bar=True)
    return results

def get_list_of_divisors_upto_number(number):
    chunk_size = int(pow(10,5))
    results = []
    for i in range(1,number+1,chunk_size):
        my_dict = {
            "start":i,
            "end":min(i+chunk_size, number+1)
        }
        results.append(my_dict)
    num_cores = max(multiprocessing.cpu_count()//2,1)
    with WorkerPool(n_jobs=num_cores,daemon=False) as pool:
        results = pool.map(get_list_of_divisors_for_range,results,progress_bar=True)
    results2 = []
    for result in results:
        results2+=result
    results = results2
    return results

def get_list_of_divisors_for_individual_range(start, end):
    end += 1
    results = []
    for i in range(start,end):
        my_dict = {"number":i}
        results.append(my_dict)
    num_cores = max(multiprocessing.cpu_count()//2,1)
    with WorkerPool(n_jobs=num_cores,daemon=False) as pool:
        results = pool.map(get_list_of_divisors,results,progress_bar=True)
    return results

if __name__ == "__main__":
    number = pow(10,1)
    results = get_list_of_divisors_upto_number(number)
    pprint(results)
    
    number = pow(10,6)
    results = get_list_of_divisors_upto_number(number)
    pprint(results[-1])
    
    start = pow(10,12)-100
    end = pow(10,12)
    results = get_list_of_divisors_for_individual_range(start,end)
    pprint(results)
    pprint(len(results))
