from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Task, TaskDependency
from .serializers import TaskSerializer

def detect_cycle(start, graph):
    visited, stack = set(), []
    def dfs(n):
        if n in stack:
            return True
        if n in visited:
            return False
        visited.add(n)
        stack.append(n)
        for x in graph.get(n, []):
            if dfs(x):
                return True
        stack.pop()
        return False
    return dfs(start)

class TaskAPI(APIView):
    def get(self, request):
        return Response(TaskSerializer(Task.objects.all(), many=True).data)

    def post(self, request):
        task = Task.objects.create(title=request.data['title'])
        return Response(TaskSerializer(task).data)

class AddDependency(APIView):
    def post(self, request, id):
        dep = request.data['depends_on_id']
        graph = {}
        for d in TaskDependency.objects.all():
            graph.setdefault(d.task_id, []).append(d.depends_on_id)
        graph.setdefault(id, []).append(dep)

        if detect_cycle(id, graph):
            return Response({'error': 'cycle'}, status=400)

        TaskDependency.objects.create(task_id=id, depends_on_id=dep)
        return Response({'ok': True})
