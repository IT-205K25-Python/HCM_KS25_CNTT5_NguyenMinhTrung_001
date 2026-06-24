
def find_by_id(product_list, id):
    for i in range(len(product_list)):
        if(product_list[i].id == id):
            return i
    return -1
