# **Serves:** research TOOL-aTetheredBrood-1
# **Caused-by:** TOOL-aTetheredBrood-1
import ctypes as C, ctypes.wintypes as W, sys, time
k=C.WinDLL('kernel32',use_last_error=True); n=C.WinDLL('ntdll')
k.OpenProcess.restype=W.HANDLE
k.OpenProcess.argtypes=[W.DWORD,W.BOOL,W.DWORD]
k.ReadProcessMemory.argtypes=[W.HANDLE,C.c_void_p,C.c_void_p,C.c_size_t,C.POINTER(C.c_size_t)]
n.NtQueryInformationProcess.argtypes=[W.HANDLE,C.c_int,C.c_void_p,W.ULONG,C.c_void_p]
class PBI(C.Structure): _fields_=[('r',C.c_void_p),('peb',C.c_void_p),('r2',C.c_void_p*2),('pid',C.c_void_p),('ppid',C.c_void_p)]
def read_bytes(h,a,nb):
    b=C.create_string_buffer(nb); g=C.c_size_t()
    if not k.ReadProcessMemory(h,a,b,nb,C.byref(g)): raise C.WinError(C.get_last_error())
    return b.raw[:g.value]
def read_env(pid):
    h=k.OpenProcess(0x1010,False,pid)   # QUERY_LIMITED|VM_READ
    if not h: raise C.WinError(C.get_last_error())
    try:
        p=PBI(); n.NtQueryInformationProcess(h,0,C.byref(p),C.sizeof(p),None)
        params=int.from_bytes(read_bytes(h,p.peb+0x20,8),'little')
        e=int.from_bytes(read_bytes(h,params+0x80,8),'little'); sz=int.from_bytes(read_bytes(h,params+0x3f0,8),'little')
        raw=read_bytes(h,e,min(sz,1<<17)).decode('utf-16-le','replace')
        return dict(x.split('=',1) for x in raw.split('\0') if '=' in x[1:])
    finally: k.CloseHandle(h)
KEYS=('CLAUDE_CODE_SESSION_ID','CLAUDE_PID','CLAUDE_PROJECT_DIR','CLAUDE_CODE_HOST_SESSION_ID','GOV_T')
if __name__=='__main__':
    for a in sys.argv[1:]:
        t=time.perf_counter()
        try: e=read_env(int(a)); print(a,{x:e.get(x) for x in KEYS},len(e),'%.2fms'%((time.perf_counter()-t)*1e3))
        except OSError as x: print(a,'ERR',x)
