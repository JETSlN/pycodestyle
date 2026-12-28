#: E111
if x > 2:
  print x
#: E111 E117
if True:
     print
#: E112
if False:
print
#: E113
print
    print
#: E114 E116
mimetype = 'application/x-directory'
     # 'httpd/unix-directory'
create_date = False
#: E116 E116 E116
def start(self):
    if True:
        self.master.start()
        # try:
            # self.master.start()
        # except MasterExit:
            # self.shutdown()
        # finally:
            # sys.exit()
#: E115 E115 E115 E115 E115 E115
def start(self):
    if True:
#       try:
#           self.master.start()
#       except MasterExit:
#           self.shutdown()
#       finally:
#           sys.exit()
        self.master.start()
#: E117
def start():
        print
#: E117 W191
def start():
		print
#: E115:4:1
def check(arg):
    if not arg:
        return False
# Handle a truthy argument.
    return True
#: E115:3:1
if ready:
    start()
# Missing indent.
    finish()
# Correctly dedented.
cleanup()
#: E115:3:1 E115:4:1
if ready:
    start()
# Still in the
# same block.

    finish()
#: Okay
if ready:
    start()
# Outside the block.
finish()
#: Okay
if ready:
    start()
# End of file.
