# T47 · QUY TẮC XÓA TÀN DƯ BỘ CŨ: thay ảnh của bộ cũ (không còn đường vẽ nào dùng) bằng ảnh 1 px lúc dựng.
#  Danh sách theo id khối <script>: src/t47_bo_cu.json. Build gọi apply_html sau dev30_rep.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v30a_rep
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def apply_html(h):
    h, n, mb = v30a_rep.strip_dead(h, ROOT + '/src/t47_bo_cu.json')
    print('t47_rep: bỏ %d ảnh bộ cũ (%.2f MB)' % (n, mb)); return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read(); open(sys.argv[2], 'w', encoding='utf-8').write(apply_html(h))
