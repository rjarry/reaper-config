# headers of the SDK of REAPER and of SWELL, see ../rpm/reaper-logic.spec
SDK ?= reaper-sdk/sdk
WDL ?= WDL/WDL
CXXFLAGS ?= -O2 -g -Wall -Wextra

flags = -std=c++20 -fPIC -fvisibility=hidden -pthread -DSWELL_PROVIDED_BY_APP
# the headers of other projects have warnings
flags += -isystem $(SDK) -isystem $(WDL)
objects = main.o ruler.o inspector.o piano_roll.o space.o swell-modstub-generic.o

reaper_logic.so: $(objects)
	$(CXX) -shared -pthread $(CXXFLAGS) $(LDFLAGS) -o $@ $^ -lxcb

%.o: %.cpp logic.h
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(flags) -c -o $@ $<

swell-modstub-generic.o: $(WDL)/swell/swell-modstub-generic.cpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) $(flags) -w -c -o $@ $<

.PHONY: clean
clean:
	rm -f *.o reaper_logic.so
