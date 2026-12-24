"""Order the fixed comparison set and the capsid gallery."""

from builders.build_pm2 import CAPSID as PM2
from builders.build_ccmv import CAPSID as CCMV
from builders.build_hk97 import CAPSID as HK97
from builders.build_stiv import CAPSID as STIV
from builders.build_stmv import CAPSID as STMV
from builders.build_douge import CAPSID as DOUGE
from builders.build_nomega import CAPSID as NOMEGA
from builders.build_sputnik import CAPSID as SPUTNIK
from builders.build_rice_dwarf import CAPSID as RICE_DWARF

COMPARISON = (STMV, CCMV, NOMEGA, HK97, DOUGE, RICE_DWARF, PM2, SPUTNIK, STIV)

# To add gallery-only entries, concatenate their tuple to COMPARISON here.
CAPSIDS = COMPARISON
