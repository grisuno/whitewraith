CC ?= gcc
CFLAGS ?= -O2 -std=c99 -D_GNU_SOURCE -Wall -Wextra
BIN := build/bin
CORE := core
TOOLS ?= ../boot/repo
CVM2 := $(TOOLS)/cvm/cvm2

CORE_SRC := $(CORE)/ww_launch.c $(CORE)/ww_loader.c $(CORE)/ww_jump.S $(CORE)/ww_tasking.c \
            $(CORE)/ww_lzss.c $(CORE)/vendor/aes/aes.c $(CORE)/vendor/aes/aes_cfb.c

BEACON_SRC := $(CORE)/ww_beacon.c $(CORE)/ww_crypto.c $(CORE)/ww_http.c \
              $(CORE)/ww_slot.c $(CORE)/ww_loader.c $(CORE)/ww_jump.S $(CORE)/ww_pipeline.c \
              $(CORE)/ww_io.c $(CORE)/ww_tasking.c $(CORE)/ww_lzss.c \
              $(CORE)/vendor/aes/aes.c $(CORE)/vendor/aes/aes_cfb.c

CVM_SRC := $(CVM2)/cvm.c $(CVM2)/cvm_jit.c $(CVM2)/cvm_jit_x86.c $(CVM2)/cvm_jit_help.c
CVM_FLAGS := -DCVM_STANDALONE -DCVM_NO_MAIN -DCVM_JIT -I$(CVM2)

all: $(BIN)/ww_launch

beacon: $(BIN)/ww_beacon

host: $(BIN)/ww_host

mock-c2: $(BIN)/ww_mock_c2

$(BIN)/ww_launch: $(CORE_SRC) $(CORE)/ww_loader.h $(CORE)/ww_tasking.h $(CORE)/ww_lzss.h
	mkdir -p $(BIN)
	$(CC) $(CFLAGS) -I$(CORE) -I$(CORE)/vendor/aes -o $@ $(CORE_SRC)

$(BIN)/ww_beacon: $(BEACON_SRC) $(CVM2)/cvm.c
	mkdir -p $(BIN)
	$(CC) $(CFLAGS) $(CVM_FLAGS) -I$(CORE) -I$(CORE)/vendor/aes -o $@ \
	    $(BEACON_SRC) $(CVM_SRC) -ldl -lssl -lcrypto

$(BIN)/ww_mock_c2: tools/ww_mock_c2.c $(CORE)/ww_crypto.c $(CORE)/ww_io.c \
                   $(CORE)/vendor/aes/aes.c $(CORE)/vendor/aes/aes_cfb.c
	mkdir -p $(BIN)
	$(CC) $(CFLAGS) -I$(CORE) -I$(CORE)/vendor/aes -o $@ tools/ww_mock_c2.c \
	    $(CORE)/ww_crypto.c $(CORE)/ww_io.c $(CORE)/vendor/aes/aes.c \
	    $(CORE)/vendor/aes/aes_cfb.c -lcrypto

tools: $(BIN)/minigcc $(BIN)/ld $(BIN)/cvm $(BIN)/cvm-dis $(BIN)/cvm-validate \
       $(BIN)/ww_host $(BIN)/ww_morph $(BIN)/ww_mock_c2

$(BIN)/minigcc: $(TOOLS)/miniGCC/minigcc.c
	mkdir -p $(BIN)
	$(CC) -O2 -std=c99 -o $@ $<

$(BIN)/ld: $(TOOLS)/ld/ld.c
	mkdir -p $(BIN)
	$(CC) -O2 -std=c99 -o $@ $<

$(BIN)/cvm: $(TOOLS)/cvm/cvm2/cvm.c
	mkdir -p $(BIN)
	$(CC) -O2 -std=c99 -D_GNU_SOURCE -DCVM_STANDALONE -DCVM_JIT -I$(CVM2) \
	    -o $@ $(CVM2)/cvm.c $(CVM2)/cvm_jit.c $(CVM2)/cvm_jit_x86.c \
	    $(CVM2)/cvm_jit_help.c -ldl

$(BIN)/ww_host: $(CORE)/ww_host.c $(CORE)/ww_slot.c $(CVM2)/cvm.c
	mkdir -p $(BIN)
	$(CC) $(CFLAGS) $(CVM_FLAGS) -I$(CORE) -o $@ $(CORE)/ww_host.c \
	    $(CORE)/ww_slot.c $(CVM_SRC) -ldl

$(BIN)/ww_morph: tools/ww_morph.c
	mkdir -p $(BIN)
	$(CC) $(CFLAGS) -o $@ $<

$(BIN)/cvm-dis: $(CVM2)/cvm_dis_main.c
	mkdir -p $(BIN)
	$(CC) -O2 -std=c99 -I$(CVM2) -o $@ $(CVM2)/cvm_dis_main.c $(CVM2)/cvm_dis.c \
	    $(CVM2)/cvm_view.c $(CVM2)/cvm_ops.c

$(BIN)/cvm-validate: $(CVM2)/cvm_val_main.c
	mkdir -p $(BIN)
	$(CC) -O2 -std=c99 -I$(CVM2) -o $@ $(CVM2)/cvm_val_main.c $(CVM2)/cvm_view.c \
	    $(CVM2)/cvm_ops.c

test: test-spec test-unit test-bdd test-integration test-mutation

test-spec:
	python3 tests/spec_check.py

test-unit:
	python3 -m pytest tests/ -q

test-bdd:
	python3 tests/bdd.py

test-integration: $(BIN)/ww_launch
	python3 tests/t_ww.py

test-mutation: $(BIN)/ww_launch
	python3 tests/mutation.py

clean:
	rm -rf $(BIN)

.PHONY: all beacon host mock-c2 tools clean test test-spec test-unit test-bdd test-integration test-mutation
