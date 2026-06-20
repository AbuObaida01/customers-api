# def batch_upsert(cursor, query , data, batch_size=1000):
#     total_records=len(data)
#     for i in range(0, total_records, batch_size):
#         batch=data[i:i+batch_size]
#         cursor.executemany(
#             query,
#             batch
#         )
#         print(
#         f"Processed {min(i+batch_size, total_records)}"
#         f"of{total_records} records"
#         )


