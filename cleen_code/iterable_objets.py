class Counter:
    def __init__(self, low, high):
        self.current = low
        self.high = high

    def __iter__(self):
        return self   # خودش iterator هست

    def __next__(self):
        if self.current > self.high:
            raise StopIteration
        else:
            self.current += 1
            return self.current -1

#for num in Counter(1, 5):
  #  print(num)

class DateRangeContainerIterable:
    def __init__(self, start_date, end_date):
        self.start_date = start_date
        self.end_date = end_date

    def __iter__(self):
        current_day = self.start_date
        while current_day < self.end_date:
            yield current_day
      #      current_day += timedelta(days=1)

#r1 = DateRangeContainerIterable(date(2018, 1, 1), date(2018, 1, 5))

#print(", ".join(map(str, r1)))
# 2018-01-01, 2018-01-02, 2018-01-03, 2018-01-04

#print(max(r1))
# 2018-01-04
#sequence
class DataRangeSequence:
    def __init__(self,start_date,end_date):
        self.start_date=start_date
        self.end_date=end_date
        self._range=self._create_range()

    def _create_range(self):
        days=[]
        current_day=self.start_date
        while current_day<self.end_date:
            days.append(current_day)
      #      current_day+=timedelta(days=1)
        return days
    
    def __getitem__(self,day_no):
        return self._range[day_no]
    
    def __len__(self):
        return len(self._range)
    

class DynamicAttributes:

    def __init__(self,attribute):
        self.attribute=attribute

    def __getattr__(self,attr):
        if attr.startswith('hello'):
            name = attr.replace('hello','')
            return f'[hello resolved]{name}'
        raise AttributeError(f'{self.__class__.__name__}has no attribute {attr}')
    
dyn= DynamicAttributes('mahdi')

#print(dyn.attribute)
#print(dyn.fallback)
#dyn.__dict__['fallback_new']= 'new value'
#print(dyn.fallback_new)
        