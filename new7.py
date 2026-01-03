main_dict={'a',:'b':2,'c:3'}

#deep copy using dict
dict_deep=dict(main_dict)
print("deepcopy",dict_copy)
print("dict_shallow",dict_shallow)
#changing value in shallowcoyp will change main_dict
dict_shallow['a']=10
print("after change in shallow copy dict:",main dict)