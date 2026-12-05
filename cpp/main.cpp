#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <stdexcept>
struct Entry{int tag,dst,value;bool branch,predicted,resolved;};
class Core{
 std::vector<Entry> rob;int next=0;std::size_t capacity;
public:
 std::map<int,int> regs;std::size_t squashed=0,retired=0;
 explicit Core(std::size_t c=16):capacity(c){if(!c)throw std::invalid_argument("capacity");}
 int issue(int dst=0,int value=0,bool branch=false,bool predicted=false){if(rob.size()==capacity)throw std::runtime_error("ROB full");rob.push_back({next++,dst,value,branch,predicted,!branch});return rob.back().tag;}
 void resolve(int tag,bool actual){auto it=std::find_if(rob.begin(),rob.end(),[&](auto e){return e.tag==tag;});if(it==rob.end()||!it->branch||it->resolved)throw std::logic_error("invalid branch");it->resolved=true;if(actual!=it->predicted){squashed+=rob.end()-it-1;rob.erase(it+1,rob.end());}}
 void retire(int width=2){if(width<1)throw std::invalid_argument("width");while(width--&&!rob.empty()&&rob.front().resolved){auto e=rob.front();if(!e.branch&&e.dst)regs[e.dst]=e.value;rob.erase(rob.begin());++retired;}}
};
int main(){Core c;int b=c.issue(0,0,true,true);c.issue(1,99);c.retire();c.resolve(b,false);c.issue(1,42);c.retire();std::cout<<c.regs.at(1)<<" squashed "<<c.squashed<<" retired "<<c.retired<<"\n";}
