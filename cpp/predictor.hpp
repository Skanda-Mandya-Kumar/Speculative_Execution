#pragma once
#include <vector>
#include <algorithm>
#include <stdexcept>
#include <utility>
#include <cstdint>
class Gshare {
 unsigned mask,history=0; std::vector<int> table;
public:
 explicit Gshare(unsigned bits=8){if(bits<1||bits>20)throw std::invalid_argument("bits");mask=(1u<<bits)-1;table.assign(mask+1,1);}
 std::pair<bool,unsigned> predict(std::uint64_t pc)const{unsigned i=((pc>>2)^history)&mask;return {table[i]>=2,i};}
 void update(unsigned i,bool taken){auto &v=table.at(i);v=std::clamp(v+(taken?1:-1),0,3);history=((history<<1)|unsigned(taken))&mask;}
};
