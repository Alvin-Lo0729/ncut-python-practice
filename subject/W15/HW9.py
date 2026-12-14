import datetime as dt


def get_weekisoweekday(date_value):
  match date_value.weekday():
    case 0:
      return "一"
    case 1:
      return "二"
    case 2:
      return "三"
    case 3:
      return "四"
    case 4:
      return "五"
    case 5:
      return "六"
    case 6:
      return "日"
  return None


event_start_date_time_str = input("請輸入活動開始日期時間：")
event_time_period = input("請輸入活動持續小時與分鐘：").split()
query_date_str = input("請輸入查詢日期：")

event_start_date_time = dt.datetime.strptime(event_start_date_time_str,
                                             "%Y-%m-%d %H:%M")
event_end_date_time = event_start_date_time + dt.timedelta(
    hours=int(event_time_period[0]),
    minutes=int(event_time_period[1]))
print(
    f'活動結束時間：{event_end_date_time.strftime("%Y-%m-%d %H:%M")}')

print(f'結束日是星期{get_weekisoweekday(event_end_date_time)}')

query_date = dt.date.strptime(query_date_str, "%Y-%m-%d")
diff = query_date - event_start_date_time.date()
print(f'距離活動開始還有 {abs(diff.days)} 天')
