import datetime as dt

event_start_date_time_str = input("請輸入活動開始日期時間：")
event_time_period = input("請輸入活動持續小時與分鐘：").split()
query_date_str = input("請輸入查詢日期：")

event_start_date_time = dt.datetime.strptime(event_start_date_time_str,
                                             "%Y-%m-%d %H:%M")
event_end_date_time = event_start_date_time + dt.timedelta(
    hours=int(event_time_period[0]),
    minutes=int(event_time_period[1]))
print(f'活動結束時間：{event_end_date_time.strftime("%Y-%m-%d %H:%M")}')
week_days = "一二三四五六日"
print(f'結束日是星期{week_days[event_end_date_time.weekday()]}')

query_date = dt.datetime.strptime(query_date_str, "%Y-%m-%d")
diff = event_start_date_time - query_date
print(f'距離活動開始還有 {diff.days} 天')
