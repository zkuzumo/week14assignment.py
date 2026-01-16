orders = [{'tracking_num': "TN100", 'customer_city': "New York"},{'tracking_num': "TN101", 'customer_city': "London"},
          {'tracking_num': "TN102", 'customer_city': "Tokyo"}]
scanned = ["TN100", "TN102", "TN999"]
def map_orders(order_log):
    order_map={}
    for log in order_log:
        tracking_num = log["tracking_num"]
        city = log["customer_city"]
        order_map[tracking_num] = city
    return order_map
def check_shipments(order_map, scanned_tracking_nums):
    order_set = set(order_map)
    scanned_set = set(scanned_tracking_nums)
    delayed_orders = order_set.difference(scanned_set)
    phantom_shipments = scanned_set.difference(order_set)
    return delayed_orders, phantom_shipments
def format_delay_notices(order_map, delayed_set):
        report = [f"DELAYED: Package {num} to {order_map[num]}" for num in delayed_set]
        report_list=list(report)
        report_list.sort(key=lambda line: order_map[line.split()[2]])
        return report_list
order_map = map_orders(orders)
delayed, phantom = check_shipments(order_map, scanned)
report = format_delay_notices(order_map, delayed)
print("Delayed Orders:", delayed)
print("Phantom Shipments:", phantom)
print("Report:", report)

 

        
