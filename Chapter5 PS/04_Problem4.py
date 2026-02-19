# Find a Length of Set().

s = set()
s.add(15)              # Both are different item in a set().
s.add("15")
s.add(15.89)            # "==" operator only check a both value not "DataType" so len(s) = 3. b/c "15 == 15.89" are same so
                        # count as a 1.
s.add(15.89)
print(len(s))