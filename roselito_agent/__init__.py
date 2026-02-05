#!/usr/bin/env python

# Copyright (C) 2025 Helio Perroni Filho (xperroni@gmail.com)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

r'''Module placeholder.
'''

import rclpy
from rclpy.node import Node
from tf2_ros import TransformException, Buffer, TransformListener
import math

class InitNode(Node):
    def __init__(self, node_name: str):
        super().__init__(node_name)

        # 1. Parâmetros Centrais
        self.declare_parameter('global_frame', 'map')
        self.declare_parameter('robot_base_frame', 'base_footprint')
        self.declare_parameter('path', 'route.pon')

        self._global_frame = self.get_parameter('global_frame').value
        self._robot_frame = self.get_parameter('robot_base_frame').value
        self._save_path = self.get_parameter('path').value

        # 2. Inicialização de TF2 (compartilhada por ambos)
        self._tf_buffer = Buffer()
        self._tf_listener = TransformListener(self._tf_buffer, self)

    # 3. Método Utilitário para pegar a posição do robô
    # Isso elimina aquele bloco try/except repetitivo nas filhas!
    def get_robot_pose(self):
        try:
            now = rclpy.time.Time()
            transform = self._tf_buffer.lookup_transform(
                self._global_frame,
                self._robot_frame,
                now
            )
            return transform.transform
        except TransformException as e:
            self.get_logger().warn(f'Falha ao obter pose: {e}')
            return None

    # 4. Método Utilitário para calcular distância euclidiana entre dois pontos
    def get_distance(self, pos1, pos2):
        # Aceita objetos com atributos x e y (como Point ou Translation)
        return math.hypot(pos1.x - pos2.x, pos1.y - pos2.y)

