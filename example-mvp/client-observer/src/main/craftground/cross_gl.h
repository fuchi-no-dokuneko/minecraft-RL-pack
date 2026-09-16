// GPL-3.0: Linux ABI declarations for the capture-only CraftGround fork.
#pragma once
#include <cstddef>
using GLubyte=unsigned char;
constexpr unsigned GL_READ_FRAMEBUFFER=0x8CA8,GL_PACK_ALIGNMENT=0x0D05;
constexpr unsigned GL_RGB=0x1907,GL_UNSIGNED_BYTE=0x1401;
extern "C" {
void glBindFramebuffer(unsigned,unsigned);
void glPixelStorei(unsigned,int);
void glReadPixels(int,int,int,int,unsigned,unsigned,void*);
}
