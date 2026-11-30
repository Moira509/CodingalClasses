def shutdown(s):
  if s == "Yes":
    print("shutting down")
  elif s == "no":
    print("abort shut down")
  else:
    print("sorry.")


x = input("Do you want to shut down? ")
shutdown(x)
