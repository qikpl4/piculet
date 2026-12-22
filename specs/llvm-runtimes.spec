Name:           llvm-runtimes
Version:        23.1.8
Release:        1
AutoReqProv:    no
Summary:        LLVM C/C++ runtimes: compiler-rt builtins, libunwind, libc++ and libc++abi
License:        Apache-2.0 WITH LLVM-exception AND MIT
URL:            https://llvm.org/
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-23.1.8/llvm-project-23.1.8.src.tar.xz
BuildRequires:  cc llvm

%description
The compiler runtime libraries for the Piculet toolchain: compiler-rt
builtins and CRT objects, libunwind, libc++ and libc++abi, built against the
musl C library with libc++ configured as the C++ standard library.

%prep
%setup -n llvm-project-23.1.8.src

%build
FLAGS="--target=x86_64-linux-musl --sysroot=/ -fuse-ld=lld -rtlib=compiler-rt"
cmake -G Ninja -S runtimes -B build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=%{_prefix} \
  -DCMAKE_C_COMPILER=/usr/bin/clang \
  -DCMAKE_CXX_COMPILER=/usr/bin/clang++ \
  -DCMAKE_C_COMPILER_TARGET=x86_64-linux-musl \
  -DCMAKE_CXX_COMPILER_TARGET=x86_64-linux-musl \
  -DCMAKE_SYSROOT=/ \
  -DLLVM_ENABLE_RUNTIMES='compiler-rt;libunwind;libcxx;libcxxabi' \
  -DCMAKE_C_FLAGS="$FLAGS" \
  -DCMAKE_CXX_FLAGS="$FLAGS -nostdlib++" \
  -DCMAKE_EXE_LINKER_FLAGS="$FLAGS -nostdlib++" \
  -DCMAKE_SHARED_LINKER_FLAGS="$FLAGS -nostdlib++" \
  -DCOMPILER_RT_BUILD_BUILTINS=ON -DCOMPILER_RT_BUILD_CRT=ON \
  -DCOMPILER_RT_DEFAULT_TARGET_ONLY=ON \
  -DCOMPILER_RT_BUILD_SANITIZERS=OFF -DCOMPILER_RT_BUILD_XRAY=OFF \
  -DCOMPILER_RT_BUILD_LIBFUZZER=OFF -DCOMPILER_RT_BUILD_PROFILE=OFF \
  -DCOMPILER_RT_BUILD_CTX_PROFILE=OFF -DCOMPILER_RT_BUILD_MEMPROF=OFF \
  -DCOMPILER_RT_BUILD_ORC=OFF -DCOMPILER_RT_BUILD_GWP_ASAN=OFF \
  -DLIBCXXABI_USE_LLVM_UNWINDER=ON \
  -DLIBCXX_USE_COMPILER_RT=ON -DLIBCXXABI_USE_COMPILER_RT=ON -DLIBUNWIND_USE_COMPILER_RT=ON \
  -DLIBCXX_HAS_MUSL_LIBC=ON \
  -DLIBCXX_ENABLE_SHARED=YES -DLIBCXXABI_ENABLE_SHARED=YES
cmake --build build %{?_smp_mflags}

%install
DESTDIR=%{buildroot} cmake --install build
# The runtimes build installs compiler-rt under /usr/lib/linux/; clang looks
# for its builtins and CRT objects in the resource directory.  Move them into
# the clang resource layout and drop the leftovers.
RES=%{buildroot}/usr/lib/clang/23/lib/x86_64-unknown-linux-musl
LL=%{buildroot}/usr/lib/linux
if [ -f "$LL/libclang_rt.builtins-x86_64.a" ]; then
  mkdir -p "$RES"
  cp "$LL/libclang_rt.builtins-x86_64.a" "$RES/libclang_rt.builtins.a"
  for s in begin end; do
    cp "$LL/clang_rt.crt$s-x86_64.o" "$RES/crt$s.o"
    cp "$LL/clang_rt.crt$s-x86_64.o" "$RES/crt${s}S.o"
    cp "$LL/clang_rt.crt$s-x86_64.o" "$RES/crt${s}T.o"
  done
  rm -rf "$LL"
fi

%files
/usr/include/__libunwind_config.h
/usr/include/c++
/usr/include/libunwind.h
/usr/include/libunwind.modulemap
/usr/include/mach-o
/usr/include/unwind.h
/usr/include/unwind_arm_ehabi.h
/usr/include/unwind_itanium.h
/usr/lib/clang/23/lib/x86_64-unknown-linux-musl
/usr/lib/libc++.a
/usr/lib/libc++.modules.json
/usr/lib/libc++.so
/usr/lib/libc++.so.1
/usr/lib/libc++.so.1.0
/usr/lib/libc++abi.a
/usr/lib/libc++abi.so
/usr/lib/libc++abi.so.1
/usr/lib/libc++abi.so.1.0
/usr/lib/libc++experimental.a
/usr/lib/libunwind.a
/usr/lib/libunwind.so
/usr/lib/libunwind.so.1
/usr/lib/libunwind.so.1.0
/usr/share/libc++
